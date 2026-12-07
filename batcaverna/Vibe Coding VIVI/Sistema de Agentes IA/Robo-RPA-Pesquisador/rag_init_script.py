import os
import time
from pypdf import PdfReader
from google import genai
from docx import Document

# Cole sua chave gratuita do Google AI Studio aqui
API_KEY = "SUA_CHAVE_API_AQUI"
client = genai.Client(api_key=API_KEY)
MODELO = "gemini-2.5-flash"


def extrair_paginas_pdf(caminho_pdf: str) -> list[dict]:
    leitor = PdfReader(caminho_pdf)
    paginas = []
    for idx, pagina in enumerate(leitor.pages, start=1):
        texto = pagina.extract_text() or ""
        if texto.strip():
            paginas.append({"pagina": idx, "conteudo": texto.strip()})
    return paginas


def buscar_contexto_relevante(
    paginas: list[dict], consulta: str, top_k: int = 4
) -> str:
    """RAG leve em memória por relevância de termos (sem precisar instalar bancos vetoriais pesados)."""
    termos = [t.lower() for t in consulta.split() if len(t) > 3]
    pontuadas = []

    for p in paginas:
        texto_lower = p["conteudo"].lower()
        score = sum(texto_lower.count(t) for t in termos)
        pontuadas.append((score, p))

    pontuadas.sort(key=lambda x: x[0], reverse=True)
    selecionadas = [p for _, p in pontuadas[:top_k]]
    return "\n\n".join(f"[Página {p['pagina']}]\n{p['conteudo']}" for p in selecionadas)


def analisar_pagina_a_pagina(paginas: list[dict]) -> list[str]:
    analises = []
    for item in paginas:
        num = item["pagina"]
        texto = item["conteudo"]
        print(f"Analisando Página {num} de {len(paginas)}...")

        prompt = (
            f"Você é um analista técnico. Faça uma extração detalhada de tudo o que consta na Página {num} abaixo.\n"
            "Liste pontos-chave, dados numéricos, regras, nomes, datas e conclusões sem omitir informações importantes.\n"
            f"Cite sempre '(Página {num})' ao final dos pontos.\n\n"
            f"TEXTO DA PÁGINA {num}:\n{texto}"
        )

        resposta = client.models.generate_content(model=MODELO, contents=prompt)
        analises.append(f"### Análise da Página {num}\n{resposta.text.strip()}")
        time.sleep(2)  # Evita bater no limite por minuto do plano gratuito

    return analises


def gerar_documento_final(
    analises_paginas: list[str], paginas_originais: list[dict], arquivo_saida: str
):
    tudo_extraido = "\n\n".join(analises_paginas)

    # Usa RAG para validar o resumo executivo e garantir precisão
    contexto_geral = buscar_contexto_relevante(
        paginas_originais, "objetivo conclusão resultados principais regras", top_k=5
    )

    prompt_consolidacao = (
        "Com base nas análises página a página abaixo e nos trechos recuperados do documento original, "
        "escreva um Relatório Técnico Detalhado em Português do Brasil.\n"
        "Estruture em:\n"
        "1. Visão Geral e Objetivo do Documento\n"
        "2. Síntese Executiva dos Principais Achados\n"
        "3. Detalhamento Completo por Seção/Página (mantendo as referências de página)\n"
        "4. Pontos de Atenção e Conclusões\n\n"
        f"TRECHOS RECUPERADOS (RAG):\n{contexto_geral}\n\n"
        f"ANÁLISES POR PÁGINA:\n{tudo_extraido}"
    )

    print("Consolidando relatório detalhado...")
    relatorio = client.models.generate_content(
        model=MODELO, contents=prompt_consolidacao
    ).text

    # Salva em Markdown
    with open(f"{arquivo_saida}.md", "w", encoding="utf-8") as f:
        f.write(relatorio)

    # Salva em Word (.docx)
    doc = Document()
    for linha in relatorio.split("\n"):
        l = linha.strip()
        if not l:
            continue
        if l.startswith("### "):
            doc.add_heading(l[4:], level=3)
        elif l.startswith("## "):
            doc.add_heading(l[3:], level=2)
        elif l.startswith("# "):
            doc.add_heading(l[2:], level=1)
        elif l.startswith(("- ", "* ")):
            doc.add_paragraph(l[2:], style="List Bullet")
        else:
            doc.add_paragraph(l)

    doc.save(f"{arquivo_saida}.docx")
    print(f"Concluído! Gerados: {arquivo_saida}.md e {arquivo_saida}.docx")


if __name__ == "__main__":
    pdf_entrada = "seu_arquivo.pdf"
    paginas = extrair_paginas_pdf(pdf_entrada)
    analises = analisar_pagina_a_pagina(paginas)
    gerar_documento_final(analises, paginas, "relatorio_detalhado_pdf")
