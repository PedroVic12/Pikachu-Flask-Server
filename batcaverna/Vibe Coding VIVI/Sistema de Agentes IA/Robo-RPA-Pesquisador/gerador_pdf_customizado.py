import io
import re
from pathlib import Path
import ollama
import requests
from PIL import Image as PILImage
from ddgs import DDGS
from docx import Document
from pypdf import PdfReader
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
)

console = Console()

# pip install ddgs requests pillow reportlab python-docx pypdf ollama rich


# Modelo local no Ollama ("qwen2.5:7b" ou "gemma2:9b")
MODELO_LOCAL = "qwen2.5:7b"


class ModeloLocalAdapter:
    """Mantém a mesma interface modelo.generate_content(prompt) do código original."""

    def __init__(self, model_name: str):
        self.model_name = model_name

    def generate_content(self, prompt: str):
        resp = ollama.chat(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}],
        )

        class ResponseObj:
            def __init__(self, text):
                self.text = text

        return ResponseObj(resp["message"]["content"])


modelo = ModeloLocalAdapter(MODELO_LOCAL)


class Agent:
    def __init__(self, role: str, goal: str, backstory: str):
        self.role = role
        self.goal = goal
        self.backstory = backstory
        console.print(
            f"[b blue]AGENTE CRIADO[/b blue] Agente [green]{self.role}[/green]"
        )

    def execute(
        self, task: str, tentativas: int, tema: str, contexto_rag: str = ""
    ) -> str:
        console.print(
            f"\n[b yellow]EXECUTANDO TAREFA[/b yellow] Agente [green]{self.role}[/green]"
        )
        results = []

        for i in range(tentativas):
            prompt = (
                f"Role: {self.role}\n"
                f"Goal: {self.goal}\n"
                f"Backstory: {self.backstory}\n"
                f"Tema: {tema}\n"
                f"Task: {task}\n\n"
                f"BASE DE CONHECIMENTO EXTRAÍDA DO RELATÓRIO (USE COMO REFERÊNCIA PRINCIPAL):\n"
                f"{contexto_rag}\n"
            )
            console.print(f"[b grey]Tentativa {i + 1} - {tentativas}[/b grey]")
            response = modelo.generate_content(prompt)
            results.append(response.text)
            preview = response.text[:500] + ("..." if len(response.text) > 500 else "")
            console.print(Panel(preview, title=f"Tentativa {i+1} - {self.role}"))

        if tentativas == 1:
            return results[0]

        console.print("[b cyan]CONSOLIDANDO OS RESULTADOS[/b cyan]")
        consolidated_prompt = (
            f"Baseado nas {tentativas} tentativas abaixo, me dê uma resposta consolidada, "
            f"completa e bem estruturada em Português do Brasil a partir dos resultados:\n\n"
            + "\n\n---\n\n".join(results)
        )
        final_response = modelo.generate_content(consolidated_prompt)
        console.print(
            f"[b green]RESPOSTA FINAL[/b green] Agente [green]{self.role}[/green]"
        )
        return final_response.text


# =====================================================================
# 1. BUSCA E DOWNLOAD AUTOMÁTICO DE IMAGENS VIA DDGS
# =====================================================================
def baixar_imagens_ddgs(
    tema: str, pasta_destino: Path, quantidade: int = 3
) -> list[Path]:
    pasta_destino.mkdir(parents=True, exist_ok=True)
    imagens_salvas = []
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    console.print(f"[b cyan]Buscando imagens no DDGS sobre:[/b cyan] '{tema}'...")

    try:
        resultados = DDGS().images(
            tema,
            region="br-pt",
            safesearch="moderate",
            max_results=quantidade * 4,
        )
    except Exception as exc:
        console.print(f"[yellow]Aviso ao buscar imagens no DDGS: {exc}[/yellow]")
        return imagens_salvas

    for item in resultados:
        if len(imagens_salvas) >= quantidade:
            break

        url = item.get("image")
        if not url:
            continue

        try:
            resp = requests.get(url, headers=headers, timeout=10)
            resp.raise_for_status()

            img_pil = PILImage.open(io.BytesIO(resp.content)).convert("RGB")

            if img_pil.width < 300 or img_pil.height < 200:
                continue

            caminho_img = pasta_destino / f"img_{len(imagens_salvas) + 1}.png"
            img_pil.save(caminho_img, format="PNG")
            imagens_salvas.append(caminho_img)
            console.print(
                f"[green]Imagem {len(imagens_salvas)}/{quantidade} salva:[/green] {caminho_img.name}"
            )

        except Exception:
            continue

    return imagens_salvas


# =====================================================================
# 2. LEITURA E RAG SOBRE O DOCUMENTO (.DOCX OU .PDF)
# =====================================================================
def carregar_chunks_documento(
    caminho_arquivo: Path, tamanho_chunk: int = 2500
) -> list[dict]:
    texto_completo = ""
    ext = caminho_arquivo.suffix.lower()

    if ext == ".docx":
        with caminho_arquivo.open("rb") as arquivo_docx:
            doc = Document(arquivo_docx)

        blocos = [p.text for p in doc.paragraphs if p.text.strip()]
        blocos.extend(
            "\n".join(
                cell.text
                for row in tabela.rows
                for cell in row.cells
                if cell.text.strip()
            )
            for tabela in doc.tables
        )
        texto_completo = "\n".join(blocos)
    elif ext == ".pdf":
        reader = PdfReader(caminho_arquivo)
        paginas = [p.extract_text() or "" for p in reader.pages]
        texto_completo = "\n".join(paginas)
    else:
        raise ValueError("Formato não suportado. Use .docx ou .pdf")

    chunks = []
    for idx in range(0, len(texto_completo), tamanho_chunk):
        trecho = texto_completo[idx : idx + tamanho_chunk]
        chunks.append({"id": (idx // tamanho_chunk) + 1, "texto": trecho})

    console.print(
        f"[green]Documento carregado:[/green] {len(chunks)} blocos indexados para RAG."
    )
    return chunks


def buscar_rag(chunks: list[dict], consulta: str, top_k: int = 8) -> str:
    palavras = [p.lower() for p in re.findall(r"\w+", consulta) if len(p) > 3]
    ranqueados = []

    for c in chunks:
        t_lower = c["texto"].lower()
        score = sum(t_lower.count(p) for p in palavras)
        ranqueados.append((score, c))

    ranqueados.sort(key=lambda x: x[0], reverse=True)
    selecionados = [c for _, c in ranqueados[:top_k]]
    return "\n\n".join(f"[Trecho #{c['id']}]\n{c['texto']}" for c in selecionados)


def ajustar_tamanho_caracteres(texto: str, alvo_caracteres: int, tema: str) -> str:
    atual = len(texto)
    margem = int(alvo_caracteres * 0.12)

    if abs(atual - alvo_caracteres) <= margem:
        return texto

    console.print(
        f"[yellow]Ajustando tamanho do texto ({atual} -> meta: ~{alvo_caracteres} caracteres)...[/yellow]"
    )
    prompt_ajuste = (
        f"Reescreva o texto abaixo sobre '{tema}' para que ele tenha EXATAMENTE cerca de "
        f"{alvo_caracteres} caracteres (contando espaços), mantendo os principais fatos, "
        f"dados e subtítulos em Markdown (use # e ## para títulos).\n"
        f"Não adicione comentários antes ou depois, entregue apenas o texto final.\n\n"
        f"TEXTO ORIGINAL:\n{texto}"
    )
    ajustado = modelo.generate_content(prompt_ajuste).text.strip()

    if len(ajustado) > alvo_caracteres + margem:
        corte = ajustado[:alvo_caracteres]
        ultimo_ponto = corte.rfind(".")
        if ultimo_ponto > int(alvo_caracteres * 0.7):
            ajustado = corte[: ultimo_ponto + 1]

    return ajustado


# =====================================================================
# 3. GERAÇÃO DO PDF CUSTOMIZADO COM REPORTLAB
# =====================================================================
def rodape_pagina(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))
    canvas.drawString(
        2 * cm,
        1.2 * cm,
        "Relatório Gerado Automaticamente via IA Local + DDGS + ReportLab",
    )
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Página {doc.page}")
    canvas.restoreState()


def criar_pdf_reportlab(
    titulo: str,
    conteudo_md: str,
    caminho_saida_pdf: Path,
    imagens: list[Path] | None = None,
):
    doc = SimpleDocTemplate(
        str(caminho_saida_pdf),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )

    styles = getSampleStyleSheet()
    estilo_titulo_capa = ParagraphStyle(
        "TituloCapa",
        parent=styles["Heading1"],
        fontSize=20,
        leading=26,
        textColor=colors.white,
        spaceAfter=10,
    )
    estilo_h1 = ParagraphStyle(
        "H1Custom",
        parent=styles["Heading1"],
        fontSize=15,
        leading=20,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=14,
        spaceAfter=6,
    )
    estilo_h2 = ParagraphStyle(
        "H2Custom",
        parent=styles["Heading2"],
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#1D4ED8"),
        spaceBefore=10,
        spaceAfter=4,
    )
    estilo_corpo = ParagraphStyle(
        "CorpoCustom",
        parent=styles["BodyText"],
        fontSize=10.5,
        leading=15,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=8,
    )

    story = []

    banner = Table(
        [[Paragraph(titulo, estilo_titulo_capa)]],
        colWidths=[A4[0] - 4 * cm],
    )
    banner.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#1E3A8A")),
                ("TOPPADDING", (0, 0), (-1, -1), 18),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 18),
                ("LEFTPADDING", (0, 0), (-1, -1), 16),
                ("RIGHTPADDING", (0, 0), (-1, -1), 16),
            ]
        )
    )
    story.append(banner)
    story.append(Spacer(1, 0.6 * cm))

    imagens_validas = [img for img in (imagens or []) if img.exists()]
    if imagens_validas:
        img_principal = Image(
            str(imagens_validas[0]), width=15 * cm, height=8.5 * cm, kind="proportional"
        )
        story.append(img_principal)
        story.append(Spacer(1, 0.5 * cm))

    linhas = conteudo_md.split("\n")
    idx_img_extra = 1

    for linha in linhas:
        l = linha.strip()
        if not l:
            continue

        l_safe = l.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

        if l_safe.startswith("## "):
            story.append(Paragraph(l_safe[3:], estilo_h2))
            if idx_img_extra < len(imagens_validas):
                img_extra = Image(
                    str(imagens_validas[idx_img_extra]),
                    width=13 * cm,
                    height=7 * cm,
                    kind="proportional",
                )
                story.append(Spacer(1, 0.2 * cm))
                story.append(img_extra)
                story.append(Spacer(1, 0.3 * cm))
                idx_img_extra += 1
        elif l_safe.startswith("# "):
            story.append(Paragraph(l_safe[2:], estilo_h1))
        elif l_safe.startswith(("- ", "* ")):
            story.append(Paragraph(f"• {l_safe[2:]}", estilo_corpo))
        else:
            story.append(Paragraph(l_safe, estilo_corpo))

    doc.build(story, onFirstPage=rodape_pagina, onLaterPages=rodape_pagina)
    console.print(f"[b green]PDF CUSTOMIZADO GERADO:[/b green] {caminho_saida_pdf}")


# =====================================================================
# 4. EXECUÇÃO PRINCIPAL
# =====================================================================
def main():
    console.print(
        Panel.fit(
            "[b white]Gerador de Relatório PDF Customizado (RAG + IA Local + DDGS + ReportLab)[/b white]\n"
            "[cyan]Lê /relatorios/arquivo.docx -> Filtra com RAG -> Baixa Imagens -> Gera PDF[/cyan]",
            border_style="blue",
        )
    )

    caminho_ref = Path(
        Prompt.ask(
            "\n[b yellow]Caminho do arquivo de referência[/b yellow]",
            default="relatorios/arquivo.docx",
        )
    )
    tema = Prompt.ask(
        "[b yellow]Qual o tema/foco principal para extrair desse relatório?[/b yellow]"
    )
    num_caracteres = IntPrompt.ask(
        "[b yellow]Quantos caracteres aproximados o texto final deve ter?[/b yellow]",
        default=4000,
    )
    qtd_imagens = IntPrompt.ask(
        "[b yellow]Quantas imagens baixar via DDGS para ilustrar o PDF?[/b yellow]",
        default=3,
    )

    if not caminho_ref.exists():
        console.print(f"[red]Arquivo não encontrado: {caminho_ref}[/red]")
        return

    imagens = []
    if qtd_imagens > 0:
        imagens = baixar_imagens_ddgs(
            tema, Path("relatorios/imagens"), quantidade=qtd_imagens
        )

    chunks = carregar_chunks_documento(caminho_ref)
    contexto_rag = buscar_rag(chunks, tema, top_k=8)

    analista = Agent(
        role="Analista de Pesquisa",
        goal="Extrair os dados, fatos e argumentos mais importantes da base pesquisada.",
        backstory="Especialista em sintetizar documentos extensos sem perder precisão técnica.",
    )
    redator = Agent(
        role="Redator Editorial",
        goal=f"Escrever um relatório envolvente, claro e bem dividido com cerca de {num_caracteres} caracteres.",
        backstory="Redator sênior especializado em publicações executivas e relatórios ilustrados.",
    )

    pesquisa_filtrada = analista.execute(
        task=f"Extraia todos os fatos relevantes, números e conclusões sobre '{tema}'.",
        tentativas=1,
        tema=tema,
        contexto_rag=contexto_rag,
    )

    texto_redigido = redator.execute(
        task=(
            f"Com base na síntese abaixo, redija um documento completo com aproximadamente "
            f"{num_caracteres} caracteres usando títulos (# e ##) e tópicos:\n\n{pesquisa_filtrada}"
        ),
        tentativas=1,
        tema=tema,
        contexto_rag=contexto_rag,
    )

    texto_final = ajustar_tamanho_caracteres(texto_redigido, num_caracteres, tema)
    console.print(
        f"[cyan]Tamanho final atingido:[/cyan] {len(texto_final)} caracteres."
    )

    saida_pdf = Path("relatorios") / "relatorio_final_customizado.pdf"
    saida_pdf.parent.mkdir(parents=True, exist_ok=True)
    criar_pdf_reportlab(tema.upper(), texto_final, saida_pdf, imagens=imagens)


if __name__ == "__main__":
    main()
