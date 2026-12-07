from dataclasses import dataclass, field
from datetime import datetime
import ipaddress
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import urldefrag, urlsplit

from ddgs import DDGS
from ddgs.exceptions import DDGSException
from docx import Document
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt


if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).parent

REPORTS_DIR = BASE_DIR / "relatorios"
SEARCH_TIMEOUT_SECONDS = 15
DEFAULT_RESULTS_PER_QUERY = 5
MAX_CONTENT_CHARS_PER_SOURCE = 50_000
SEARCH_BACKENDS = ("bing", "auto")
SEARCH_DIMENSIONS = (
    "",
    "conceitos fundamentos funcionamento",
    "Brasil situação atual projetos políticas legislação",
    "benefícios riscos custos impactos",
    "pesquisas estudos recentes dados tendências",
)

console = Console()


@dataclass
class ResearchSource:
    title: str
    url: str
    snippet: str
    provider: str
    queries: list[str] = field(default_factory=list)
    content: str = ""
    content_error: str | None = None
    content_truncated: bool = False


@dataclass
class SearchRun:
    query: str
    source_urls: list[str] = field(default_factory=list)
    error: str | None = None


@dataclass
class ResearchCollection:
    topic: str
    generated_at: datetime
    searches: list[SearchRun]
    sources: list[ResearchSource]


def build_search_queries(topic: str) -> list[str]:
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        raise ValueError("O tema da pesquisa não pode ficar vazio.")
    return [
        f"{cleaned_topic} {dimension}".strip()
        for dimension in SEARCH_DIMENSIONS
    ]


def normalize_public_url(value: object) -> str | None:
    if not isinstance(value, str):
        return None

    url = urldefrag(value.strip())[0]
    parsed = urlsplit(url)
    hostname = (parsed.hostname or "").lower()
    if (
        parsed.scheme not in {"http", "https"}
        or not hostname
        or parsed.username is not None
        or parsed.password is not None
    ):
        return None
    if hostname == "localhost" or hostname.endswith((".localhost", ".local")):
        return None

    try:
        address = ipaddress.ip_address(hostname)
    except ValueError:
        pass
    else:
        if not address.is_global:
            return None

    return url


def _as_text(value: object) -> str:
    return value.strip() if isinstance(value, str) else ""


def collect_research(topic: str) -> ResearchCollection:
    queries = build_search_queries(topic)
    search_runs: list[SearchRun] = []
    sources_by_url: dict[str, ResearchSource] = {}
    generated_at = datetime.now().astimezone()

    with DDGS(timeout=SEARCH_TIMEOUT_SECONDS) as search_client:
        for index, query in enumerate(queries, start=1):
            console.rule(f"[cyan]Pesquisa {index}/{len(queries)}[/cyan]")
            console.print(query, markup=False)
            search_run = SearchRun(query=query)
            backend_errors: list[str] = []
            for backend in SEARCH_BACKENDS:
                if len(search_run.source_urls) >= DEFAULT_RESULTS_PER_QUERY:
                    break
                try:
                    results = search_client.text(
                        query,
                        region="br-pt",
                        safesearch="moderate",
                        max_results=DEFAULT_RESULTS_PER_QUERY,
                        backend=backend,
                    )
                except DDGSException as exc:
                    backend_errors.append(f"{backend}: {exc}")
                    continue

                for result in results:
                    url = normalize_public_url(
                        result.get("href") or result.get("url")
                    )
                    if not url:
                        continue

                    source = sources_by_url.get(url)
                    if source is None:
                        source = ResearchSource(
                            title=_as_text(result.get("title")) or url,
                            url=url,
                            snippet=_as_text(result.get("body")),
                            provider=(
                                _as_text(result.get("source"))
                                or _as_text(result.get("provider"))
                                or backend
                            ),
                            queries=[query],
                        )
                        sources_by_url[url] = source
                    else:
                        if query not in source.queries:
                            source.queries.append(query)
                        if not source.snippet:
                            source.snippet = _as_text(result.get("body"))

                    if url not in search_run.source_urls:
                        search_run.source_urls.append(url)

            if not search_run.source_urls:
                search_run.error = "Nenhum backend retornou links válidos."
                if backend_errors:
                    search_run.error += " " + " | ".join(backend_errors)
                console.print(f"[yellow]{search_run.error}[/yellow]")
            else:
                console.print(
                    f"[green]{len(search_run.source_urls)} resultado(s) coletado(s).[/green]"
                )
                if backend_errors:
                    search_run.error = (
                        "Alguns buscadores não responderam: "
                        + " | ".join(backend_errors)
                    )
                    console.print(f"[yellow]{search_run.error}[/yellow]")
            search_runs.append(search_run)

        sources = list(sources_by_url.values())
        for index, source in enumerate(sources, start=1):
            console.print(
                f"[cyan]Extraindo conteúdo {index}/{len(sources)}:[/cyan] {source.title}"
            )
            try:
                extracted = search_client.extract(
                    source.url,
                    fmt="text_markdown",
                )
            except DDGSException as exc:
                source.content_error = f"Falha ao extrair a página: {exc}"
                console.print(f"[yellow]{source.content_error}[/yellow]")
                continue

            content_value = extracted.get("content", "")
            if isinstance(content_value, bytes):
                content = content_value.decode("utf-8", errors="replace")
            else:
                content = _as_text(content_value)

            if not content:
                source.content_error = "A página não retornou conteúdo textual."
                console.print(f"[yellow]{source.content_error}[/yellow]")
                continue
            if len(content) > MAX_CONTENT_CHARS_PER_SOURCE:
                source.content = content[:MAX_CONTENT_CHARS_PER_SOURCE]
                source.content_truncated = True
            else:
                source.content = content

    return ResearchCollection(
        topic=topic,
        generated_at=generated_at,
        searches=search_runs,
        sources=list(sources_by_url.values()),
    )


def _markdown_report(collection: ResearchCollection) -> str:
    lines = [
        f"# Relatório de pesquisa: {collection.topic}",
        "",
        f"- **Gerado em:** {collection.generated_at.strftime('%d/%m/%Y %H:%M %Z')}",
        "- **Mecanismo:** biblioteca DDGS, sem navegador ou chave de API.",
        f"- **Buscas temáticas realizadas:** {len(collection.searches)}",
        f"- **Fontes únicas encontradas:** {len(collection.sources)}",
        "",
        "O relatório reúne trechos dos resultados e conteúdo textual extraído "
        "das páginas públicas. Páginas indisponíveis, paywalls e limites dos "
        "buscadores podem impedir a extração integral.",
        "",
        "## Resultados de cada busca",
        "",
    ]

    sources_by_url = {source.url: source for source in collection.sources}
    for index, search in enumerate(collection.searches, start=1):
        lines.extend([f"### Busca {index}: {search.query}", ""])
        if search.error:
            lines.extend([f"> Aviso: {search.error}", ""])
        if not search.source_urls:
            lines.extend(["Nenhum link foi coletado para esta busca.", ""])
            continue

        for result_index, url in enumerate(search.source_urls, start=1):
            source = sources_by_url[url]
            lines.append(f"{result_index}. [{source.title}]({source.url})")
            if source.snippet:
                lines.append(f"   - **Trecho do buscador:** {source.snippet}")
        lines.append("")

    lines.extend(["## Conteúdo extraído das fontes", ""])
    if not collection.sources:
        lines.extend(
            [
                "Nenhuma fonte foi coletada. Consulte os avisos por busca acima.",
                "",
            ]
        )

    for index, source in enumerate(collection.sources, start=1):
        lines.extend(
            [
                f"### Fonte {index}: {source.title}",
                "",
                f"- **Referência:** {source.url}",
                f"- **Mecanismo informado:** {source.provider}",
                f"- **Encontrada nas buscas:** {', '.join(source.queries)}",
                "",
            ]
        )
        if source.content:
            lines.append(source.content)
            if source.content_truncated:
                lines.append(
                    "\n> O conteúdo foi limitado a "
                    f"{MAX_CONTENT_CHARS_PER_SOURCE:,} caracteres."
                )
        elif source.content_error:
            lines.append(f"> {source.content_error}")
        else:
            lines.append("> Nenhum conteúdo textual foi extraído.")
        lines.append("")

    lines.extend(["## Referências", ""])
    lines.extend(
        f"{index}. [{source.title}]({source.url})"
        for index, source in enumerate(collection.sources, start=1)
    )
    if not collection.sources:
        lines.append("Nenhuma referência foi coletada.")
    lines.append("")
    return "\n".join(lines)


def _markdown_to_word(markdown: str, destination: Path) -> None:
    document = Document()
    for line in markdown.splitlines():
        text = line.strip()
        if not text:
            continue
        if text.startswith("### "):
            document.add_heading(text[4:], level=3)
        elif text.startswith("## "):
            document.add_heading(text[3:], level=2)
        elif text.startswith("# "):
            document.add_heading(text[2:], level=1)
        elif text.startswith("- "):
            document.add_paragraph(text[2:], style="List Bullet")
        elif re.match(r"^\d+\.\s", text):
            document.add_paragraph(
                re.sub(r"^\d+\.\s", "", text),
                style="List Number",
            )
        elif text.startswith("> "):
            document.add_paragraph(text[2:], style="Quote")
        else:
            document.add_paragraph(text)
    document.save(str(destination))


def _topic_slug(topic: str) -> str:
    normalized = unicodedata.normalize("NFKD", topic)
    ascii_topic = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_topic).strip("-")
    return (slug or "pesquisa")[:60]


def save_reports(collection: ResearchCollection) -> tuple[Path, Path]:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = collection.generated_at.strftime("%Y%m%d_%H%M%S_%f")
    filename_base = f"{_topic_slug(collection.topic)}_{timestamp}"
    markdown_path = REPORTS_DIR / f"{filename_base}.md"
    word_path = REPORTS_DIR / f"{filename_base}.docx"
    markdown = _markdown_report(collection)
    markdown_path.write_text(markdown, encoding="utf-8")
    _markdown_to_word(markdown, word_path)
    return markdown_path, word_path


def main() -> int:
    console.print(
        Panel.fit(
            "[b white]Pesquisador Web[/b white]\n"
            "[cyan]DDGS -> cinco buscas -> conteúdo das fontes -> Markdown e Word[/cyan]",
            border_style="blue",
        )
    )
    topic = Prompt.ask(
        "\n[b yellow]Digite o tema que deseja pesquisar[/b yellow]"
    ).strip()
    if not topic:
        console.print("[red]Nenhum tema informado. Encerrando.[/red]")
        return 1

    try:
        collection = collect_research(topic)
        markdown_path, word_path = save_reports(collection)
    except DDGSException as exc:
        console.print(f"[red]Falha no serviço de pesquisa DDGS: {exc}[/red]")
        return 1
    except OSError as exc:
        console.print(f"[red]Não foi possível salvar os relatórios: {exc}[/red]")
        return 1

    if collection.sources:
        console.print(
            f"\n[green]{len(collection.sources)} fonte(s) única(s) coletada(s).[/green]"
        )
    else:
        console.print(
            "\n[yellow]Nenhuma fonte retornou. Os relatórios com os avisos "
            "foram salvos mesmo assim.[/yellow]"
        )
    console.print(f"[green]Markdown:[/green] {markdown_path}")
    console.print(f"[green]Word:[/green] {word_path}")
    if sys.stdin.isatty():
        Prompt.ask("\n[b cyan]Processo finalizado. Pressione ENTER para sair[/b cyan]", default="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
