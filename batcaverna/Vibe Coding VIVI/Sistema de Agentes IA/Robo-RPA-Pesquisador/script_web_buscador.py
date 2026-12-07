from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
import sys
from urllib.parse import quote_plus, urldefrag, urlsplit

from docx import Document
from playwright.sync_api import (
    Browser,
    Page,
    Playwright,
    TimeoutError as PlaywrightTimeoutError,
    Error as PlaywrightError,
    sync_playwright,
)
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt


console = Console()

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).parent

SEARCH_DIMENSIONS = (
    "",
    "conceitos fundamentos",
    "história contexto evolução",
    "aplicações exemplos casos",
    "pesquisas estudos dados estatísticas",
    "benefícios vantagens",
    "riscos desafios limitações",
    "legislação normas regulamentação",
    "tendências perspectivas futuras",
)
RESULTS_PER_QUERY = 3
MAX_EXCERPT_LENGTH = 5000


@dataclass
class ResearchSource:
    title: str
    url: str
    snippet: str
    queries: list[str] = field(default_factory=list)
    content: str = ""


def build_search_queries(topic: str) -> list[str]:
    return [
        f"{topic} {dimension}".strip()
        for dimension in SEARCH_DIMENSIONS
    ]


class GoogleResearcher:
    """Pesquisa resultados públicos do Google usando o Google Chrome."""

    def __init__(self) -> None:
        self.playwright: Playwright | None = None
        self.browser: Browser | None = None
        self.page: Page | None = None

    def start(self) -> None:
        console.print("[cyan]Abrindo o Google Chrome para pesquisar no Google...[/cyan]")
        self.playwright = sync_playwright().start()
        try:
            self.browser = self.playwright.chromium.launch(
                channel="chrome",
                headless=False,
            )
        except PlaywrightError as exc:
            self.close()
            raise RuntimeError(
                "Não foi possível iniciar o Google Chrome. Instale o Chrome "
                "ou execute `playwright install chrome` e tente novamente."
            ) from exc
        self.page = self.browser.new_page()

    def close(self) -> None:
        try:
            if self.browser is not None:
                self.browser.close()
        finally:
            if self.playwright is not None:
                self.playwright.stop()
            self.page = None
            self.browser = None
            self.playwright = None

    def _get_page(self) -> Page:
        if self.page is None:
            raise RuntimeError("O navegador ainda não foi iniciado.")
        return self.page

    @staticmethod
    def _is_web_url(url: str) -> bool:
        parsed = urlsplit(url)
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)

    def _read_search_results(self, query: str) -> list[ResearchSource]:
        page = self._get_page()
        search_url = f"https://www.google.com/search?q={quote_plus(query)}&num=10"
        page.goto(search_url, wait_until="domcontentloaded", timeout=30000)
        try:
            page.locator("#search").wait_for(state="visible", timeout=15000)
        except PlaywrightTimeoutError as exc:
            raise RuntimeError(
                "O Google não exibiu os resultados. Verifique a conexão, "
                "eventual pedido de consentimento ou bloqueio da página."
            ) from exc

        results: list[ResearchSource] = []
        cards = page.locator("div.MjjYud")
        for index in range(cards.count()):
            card = cards.nth(index)
            heading = card.locator("h3").first
            if heading.count() == 0:
                continue

            link = heading.locator("xpath=ancestor::a[1]")
            url = link.get_attribute("href") or ""
            if not self._is_web_url(url):
                continue

            title = heading.inner_text().strip()
            if not title:
                continue
            snippet_locator = card.locator("div.VwiC3b").first
            snippet = (
                snippet_locator.inner_text().strip()
                if snippet_locator.count()
                else ""
            )
            results.append(
                ResearchSource(
                    title=title,
                    url=urldefrag(url)[0],
                    snippet=snippet,
                    queries=[query],
                )
            )
            if len(results) >= RESULTS_PER_QUERY:
                break
        return results

    def _read_source_content(self, source: ResearchSource) -> None:
        page = self._get_page()
        try:
            page.goto(source.url, wait_until="domcontentloaded", timeout=20000)
            source_title = page.title().strip()
            if source_title:
                source.title = source_title
            body_text = page.locator("body").inner_text(timeout=10000)
        except PlaywrightTimeoutError as exc:
            source.content = (
                f"Não foi possível carregar o conteúdo completo da página: {exc}"
            )
            console.print(f"[yellow]Tempo esgotado ao ler {source.url}[/yellow]")
            return
        except PlaywrightError as exc:
            source.content = f"Erro ao acessar a página: {exc}"
            console.print(f"[yellow]Falha ao ler {source.url}: {exc}[/yellow]")
            return

        cleaned_text = " ".join(body_text.split())
        if len(cleaned_text) > MAX_EXCERPT_LENGTH:
            cleaned_text = cleaned_text[:MAX_EXCERPT_LENGTH].rsplit(" ", 1)[0] + "..."
        source.content = cleaned_text or "A página não apresentou texto legível."

    def research(self, topic: str) -> list[ResearchSource]:
        unique_sources: dict[str, ResearchSource] = {}
        queries = build_search_queries(topic)

        for index, query in enumerate(queries, start=1):
            console.print(
                f"[cyan]Pesquisa {index}/{len(queries)}:[/cyan] {query}"
            )
            for result in self._read_search_results(query):
                existing = unique_sources.get(result.url)
                if existing is None:
                    unique_sources[result.url] = result
                elif query not in existing.queries:
                    existing.queries.append(query)

        sources = list(unique_sources.values())
        if not sources:
            raise RuntimeError(
                "A pesquisa não encontrou resultados públicos. "
                "Verifique se o Google carregou normalmente e tente outro tema."
            )

        console.print(
            f"[green]{len(sources)} fontes encontradas; lendo o conteúdo das páginas...[/green]"
        )
        for index, source in enumerate(sources, start=1):
            console.print(
                f"[grey62]Fonte {index}/{len(sources)}: {source.title}[/grey62]"
            )
            self._read_source_content(source)
        return sources


def build_markdown_report(topic: str, sources: list[ResearchSource]) -> str:
    generated_at = datetime.now().astimezone().strftime("%d/%m/%Y %H:%M")
    lines = [
        f"# Relatório de pesquisa: {topic}",
        "",
        f"- **Gerado em:** {generated_at}",
        "- **Pesquisa:** Google, acessado pelo Google Chrome.",
        "- **Escopo:** busca exploratória em conceitos, contexto, aplicações, estudos, benefícios, riscos, legislação e tendências.",
        "",
        "Este relatório reúne resultados e trechos encontrados nas páginas consultadas. "
        "Confira as fontes originais para validar contexto, atualização e precisão; "
        "a busca não garante cobertura exaustiva do tema.",
        "",
        "## Conteúdo pesquisado",
        "",
    ]

    for index, source in enumerate(sources, start=1):
        lines.extend(
            [
                f"### {index}. {source.title}",
                "",
                f"- **Link de referência:** {source.url}",
                f"- **Buscas relacionadas:** {', '.join(source.queries)}",
            ]
        )
        if source.snippet:
            lines.append(f"- **Resumo exibido pelo Google:** {source.snippet}")
        lines.extend(
            [
                "",
                source.content or source.snippet or "Nenhum texto foi extraído desta fonte.",
                "",
            ]
        )

    lines.extend(["## Referências", ""])
    lines.extend(f"{index}. [{source.title}]({source.url})" for index, source in enumerate(sources, start=1))
    lines.append("")
    return "\n".join(lines)


def save_report(markdown: str) -> tuple[Path, Path]:
    markdown_path = BASE_DIR / "documento.md"
    word_path = BASE_DIR / "relatorio_pesquisa.docx"
    markdown_path.write_text(markdown, encoding="utf-8")

    document = Document()
    for line in markdown.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("### "):
            document.add_heading(stripped[4:], level=3)
        elif stripped.startswith("## "):
            document.add_heading(stripped[3:], level=2)
        elif stripped.startswith("# "):
            document.add_heading(stripped[2:], level=1)
        elif stripped.startswith("- "):
            document.add_paragraph(stripped[2:], style="List Bullet")
        else:
            document.add_paragraph(stripped)
    document.save(str(word_path))
    return markdown_path, word_path


def main() -> int:
    console.print(
        Panel.fit(
            "[b white]Pesquisador do Google com Google Chrome[/b white]\n"
            "[cyan]Pesquisa ampla -> fontes e trechos -> Markdown e Word[/cyan]",
            border_style="blue",
        )
    )
    topic = Prompt.ask("\n[b yellow]Digite o tema que deseja pesquisar[/b yellow]").strip()
    if not topic:
        console.print("[red]Nenhum tema informado. Encerrando.[/red]")
        return 1

    researcher = GoogleResearcher()
    try:
        researcher.start()
        sources = researcher.research(topic)
    except (PlaywrightError, RuntimeError) as exc:
        console.print(f"[red]Erro durante a pesquisa: {exc}[/red]")
        return 1
    finally:
        researcher.close()

    try:
        markdown_path, word_path = save_report(
            build_markdown_report(topic, sources)
        )
    except OSError as exc:
        console.print(f"[red]Erro ao salvar os documentos: {exc}[/red]")
        return 1

    console.print(f"[green]Markdown gerado:[/green] {markdown_path}")
    console.print(f"[green]Documento Word gerado:[/green] {word_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
