from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from zipfile import BadZipFile

import ollama
from docx import Document
from docx.opc.exceptions import PackageNotFoundError
from rich.console import Console
from rich.panel import Panel
from rich.prompt import IntPrompt, Prompt


BASE_DIR = Path(__file__).resolve().parent
MODELO_LOCAL = "qwen2.5:7b"
TAMANHO_CHUNK = 2600
SOBREPOSICAO_CHUNK = 300
MAX_REFERENCIAS_NO_PROMPT = 20
MAX_TRECHOS_NO_PROMPT = 16

console = Console()

STOPWORDS = {
    "a",
    "ao",
    "aos",
    "as",
    "com",
    "como",
    "da",
    "das",
    "de",
    "do",
    "dos",
    "e",
    "em",
    "entre",
    "essa",
    "esse",
    "esta",
    "este",
    "na",
    "nas",
    "no",
    "nos",
    "o",
    "os",
    "ou",
    "para",
    "pela",
    "pelas",
    "pelo",
    "pelos",
    "por",
    "que",
    "se",
    "sobre",
    "um",
    "uma",
}


@dataclass(frozen=True)
class Trecho:
    id: int
    texto: str


def _normalizar(texto: str) -> str:
    decomposed = unicodedata.normalize("NFKD", texto.casefold())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def _tokenizar(texto: str) -> list[str]:
    return [
        token
        for token in re.findall(r"\w+", _normalizar(texto))
        if len(token) > 2 and token not in STOPWORDS
    ]


def _localizar_docx_mais_recente() -> Path | None:
    pasta_relatorios = BASE_DIR / "relatorios"
    arquivos = [
        caminho
        for caminho in pasta_relatorios.glob("*.docx")
        if caminho.is_file()
    ] if pasta_relatorios.is_dir() else []
    return max(arquivos, key=lambda caminho: caminho.stat().st_mtime) if arquivos else None


def _adicionar_paragrafo_a_chunks(
    paragrafo: str,
    texto_atual: str,
    chunks: list[Trecho],
) -> str:
    partes = []
    restante = paragrafo.strip()
    tamanho_parte = TAMANHO_CHUNK - SOBREPOSICAO_CHUNK - 1
    while len(restante) > tamanho_parte:
        ponto_corte = restante.rfind(" ", 0, tamanho_parte)
        if ponto_corte < tamanho_parte // 2:
            ponto_corte = tamanho_parte
        partes.append(restante[:ponto_corte].strip())
        restante = restante[ponto_corte:].strip()
    if restante:
        partes.append(restante)

    for parte in partes:
        candidato = f"{texto_atual}\n{parte}".strip() if texto_atual else parte
        if texto_atual and len(candidato) > TAMANHO_CHUNK:
            chunks.append(Trecho(id=len(chunks) + 1, texto=texto_atual))
            sobreposicao = texto_atual[-SOBREPOSICAO_CHUNK:].strip()
            texto_atual = f"{sobreposicao}\n{parte}".strip()
        else:
            texto_atual = candidato
    return texto_atual


def carregar_chunks_docx(caminho_arquivo: str | Path) -> tuple[list[Trecho], list[str]]:
    caminho = Path(caminho_arquivo).expanduser()
    if not caminho.is_file():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
    if caminho.suffix.lower() != ".docx":
        raise ValueError("O arquivo informado precisa ter a extensão .docx.")

    try:
        documento = Document(str(caminho))
    except (BadZipFile, PackageNotFoundError) as exc:
        raise ValueError(
            "O arquivo não é um DOCX válido. Selecione o documento Word original, "
            "não um arquivo renomeado para .docx."
        ) from exc

    blocos: list[str] = []
    blocos.extend(
        paragrafo.text.strip()
        for paragrafo in documento.paragraphs
        if paragrafo.text.strip()
    )
    for tabela in documento.tables:
        for linha in tabela.rows:
            texto_linha = " | ".join(
                celula.text.strip()
                for celula in linha.cells
                if celula.text.strip()
            )
            if texto_linha:
                blocos.append(texto_linha)

    chunks: list[Trecho] = []
    texto_atual = ""
    for bloco in blocos:
        texto_atual = _adicionar_paragrafo_a_chunks(bloco, texto_atual, chunks)
    if texto_atual:
        chunks.append(Trecho(id=len(chunks) + 1, texto=texto_atual))
    if not chunks:
        raise ValueError("O DOCX não contém parágrafos ou tabelas com texto.")

    referencias: list[str] = []
    vistas: set[str] = set()
    padrao_link = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
    for bloco in blocos:
        for titulo, url in padrao_link.findall(bloco):
            referencia = f"- [{titulo}]({url.rstrip('.,;')})"
            if referencia not in vistas:
                vistas.add(referencia)
                referencias.append(referencia)

    console.print(
        f"[green]DOCX lido:[/green] {len(blocos):,} blocos de texto, "
        f"{len(chunks):,} trechos indexados; {len(referencias):,} links."
    )
    return chunks, referencias


def buscar_trechos_relevantes(
    chunks: list[Trecho], consulta: str, top_k: int = 12
) -> list[Trecho]:
    if not 1 <= top_k <= MAX_TRECHOS_NO_PROMPT:
        raise ValueError(
            f"A quantidade de trechos deve estar entre 1 e {MAX_TRECHOS_NO_PROMPT}."
        )
    termos_consulta = set(_tokenizar(consulta))
    if not termos_consulta:
        raise ValueError("Informe um tema com palavras suficientes para a busca.")

    documentos = [_tokenizar(chunk.texto) for chunk in chunks]
    frequencias_documentos: Counter[str] = Counter()
    contagens = [Counter(termos) for termos in documentos]
    for termos in documentos:
        frequencias_documentos.update(set(termos))

    quantidade_documentos = len(chunks)
    tamanho_medio = sum(map(len, documentos)) / max(quantidade_documentos, 1)
    resultados: list[tuple[float, Trecho]] = []
    for chunk, termos, contagem in zip(chunks, documentos, contagens):
        tamanho = len(termos)
        pontuacao = 0.0
        for termo in termos_consulta:
            frequencia = contagem.get(termo, 0)
            if not frequencia:
                continue
            frequencia_documental = frequencias_documentos[termo]
            idf = math.log(
                1
                + (quantidade_documentos - frequencia_documental + 0.5)
                / (frequencia_documental + 0.5)
            )
            normalizador = frequencia + 1.5 * (
                0.25 + 0.75 * tamanho / max(tamanho_medio, 1)
            )
            pontuacao += idf * (frequencia * 2.5) / normalizador
        if pontuacao > 0:
            resultados.append((pontuacao, chunk))

    if not resultados:
        raise ValueError(
            "Nenhum trecho corresponde ao tema informado. Tente reformular a busca."
        )

    resultados.sort(key=lambda item: (-item[0], item[1].id))
    return [chunk for _, chunk in resultados[: max(1, top_k)]]


def gerar_relatorio_rag(
    caminho_arquivo: str | Path,
    tema: str,
    top_k: int = 12,
    caminho_saida: str | Path | None = None,
) -> Path:
    """Recupera trechos relevantes de um DOCX extenso e redige um relatório."""
    chunks, referencias = carregar_chunks_docx(caminho_arquivo)
    trechos = buscar_trechos_relevantes(chunks, tema, top_k=top_k)

    contexto = "\n\n".join(
        f"[Trecho #{trecho.id}]\n{trecho.texto}" for trecho in trechos
    )
    if referencias:
        contexto += (
            "\n\nREFERÊNCIAS ENCONTRADAS NO DOCX "
            "(use somente estas; não invente links):\n"
            + "\n".join(referencias[:MAX_REFERENCIAS_NO_PROMPT])
        )

    prompt = f"""Redija em português do Brasil um relatório bem estruturado sobre: {tema}

Use exclusivamente os trechos recuperados do DOCX abaixo. Sintetize evidências,
dados, conceitos, aplicações, riscos e conclusões que sejam pertinentes ao tema.
Não invente fatos, números, citações ou URLs. Indique quando os trechos não
trouxerem informação suficiente. Preserve os identificadores [Trecho #N] junto
às afirmações relevantes e inclua uma seção de referências somente com links
fornecidos no contexto.

TRECHOS RECUPERADOS:
{contexto}
"""

    console.print(
        f"[cyan]Gerando relatório com {len(trechos)} trechos relevantes "
        f"de {len(chunks)} disponíveis usando {MODELO_LOCAL}...[/cyan]"
    )
    try:
        resposta = ollama.chat(
            model=MODELO_LOCAL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é um analista de pesquisa. Seja fiel às fontes e "
                        "deixe explícita qualquer lacuna de informação."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            options={"num_ctx": 16384, "temperature": 0.2},
        )
    except ollama.RequestError as exc:
        raise RuntimeError(
            "Não foi possível conectar ao Ollama. Inicie o Ollama e tente novamente."
        ) from exc
    except ollama.ResponseError as exc:
        if "not found" in str(exc).casefold():
            raise RuntimeError(
                f"O modelo {MODELO_LOCAL} não está instalado. Execute: "
                f"ollama pull {MODELO_LOCAL}"
            ) from exc
        raise RuntimeError(f"O Ollama retornou um erro: {exc}") from exc

    conteudo_relatorio = resposta.message.content
    if not conteudo_relatorio or not conteudo_relatorio.strip():
        raise RuntimeError("O modelo Ollama retornou um relatório vazio.")
    texto_relatorio = conteudo_relatorio.strip()

    origem = Path(caminho_arquivo).expanduser()
    if caminho_saida is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        destino = origem.parent / f"{origem.stem}_relatorio_rag_{timestamp}.md"
    else:
        destino = Path(caminho_saida).expanduser()
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto_relatorio + "\n", encoding="utf-8")
    return destino


def main() -> int:
    console.print(
        Panel.fit(
            "[b white]Relatório RAG local para DOCX extenso[/b white]\n"
            "[cyan]Extrai e divide o Word em trechos, recupera os mais relevantes "
            "e redige com Qwen via Ollama.[/cyan]",
            border_style="blue",
        )
    )

    docx_recente = _localizar_docx_mais_recente()
    caminho_padrao = str(docx_recente) if docx_recente else ""
    caminho_entrada = Prompt.ask(
        "[yellow]Caminho do arquivo DOCX[/yellow]",
        default=caminho_padrao,
    ).strip().strip('"')
    if not caminho_entrada:
        console.print("[red]Informe o caminho do arquivo DOCX.[/red]")
        return 1

    tema = Prompt.ask("[yellow]Tema da pesquisa para o relatório[/yellow]").strip()
    if not tema:
        console.print("[red]O tema não pode ficar vazio.[/red]")
        return 1

    top_k = IntPrompt.ask(
        "[yellow]Quantidade de trechos relevantes para o modelo[/yellow]",
        default=12,
    )
    if not 1 <= top_k <= MAX_TRECHOS_NO_PROMPT:
        console.print(
            f"[red]A quantidade de trechos deve ficar entre 1 e "
            f"{MAX_TRECHOS_NO_PROMPT}.[/red]"
        )
        return 1

    try:
        caminho_saida = gerar_relatorio_rag(caminho_entrada, tema, top_k=top_k)
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        console.print(f"[red]Não foi possível gerar o relatório: {exc}[/red]")
        return 1

    console.print(f"[bold green]Relatório gerado:[/bold green] {caminho_saida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
