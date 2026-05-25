#!/usr/bin/env python3
"""
wiki_tool.py — CLI para operações no vault LLM Wiki

Uso:
  python scripts/wiki_tool.py scan              # Fontes raw não processadas
  python scripts/wiki_tool.py build-index       # Reconstrói wiki/index.md
  python scripts/wiki_tool.py search <query>    # Busca full-text no wiki
  python scripts/wiki_tool.py lint              # Health-check do vault
  python scripts/wiki_tool.py audit             # Auditoria de estrutura
  python scripts/wiki_tool.py stats             # Estatísticas do vault
  python scripts/wiki_tool.py log [--last N]    # Últimas N entradas do log
  python scripts/wiki_tool.py daily             # Sumário de standup (ontem + hoje)
"""

import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

ROOT = Path(__file__).parent.parent
RAW = ROOT / "raw"
WIKI = ROOT / "wiki"
SCHEMA = ROOT / "schema"
DAILY = ROOT / "raw" / "daily"
INDEX = WIKI / "index.md"
LOG = WIKI / "log.md"

WIKI_SUBDIRS = ["entities", "concepts", "decisions", "topics", "projects", "prds", "stories"]
RAW_SUBDIRS = ["docs", "meetings", "articles", "projects", "repos", "standards", "daily", "briefs"]

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def parse_frontmatter(text: str) -> dict:
    """Extract YAML frontmatter as a dict of raw string values (no pyyaml dependency)."""
    fm: dict = {}
    if not text.startswith("---"):
        return fm
    end = text.find("\n---", 3)
    if end == -1:
        return fm
    block = text[4:end]
    for line in block.splitlines():
        if ":" in line:
            key, _, val = line.partition(":")
            fm[key.strip()] = val.strip()
    return fm


def all_wiki_pages() -> list[Path]:
    pages = []
    for sub in WIKI_SUBDIRS:
        pages.extend((WIKI / sub).glob("*.md"))
    return pages


def all_raw_files() -> list[Path]:
    files = []
    for sub in RAW_SUBDIRS:
        files.extend((RAW / sub).glob("**/*.md"))
    return files


def wiki_page_titles() -> tuple[dict[str, Path], set[str]]:
    """Return (title_map, alias_set) for all wiki pages.

    title_map maps every resolvable name (title + aliases) to its file path.
    alias_set contains names that are aliases, not canonical titles — these
    are excluded from the orphan check since they won't have inbound links.
    """
    titles: dict[str, Path] = {}
    aliases: set[str] = set()
    for p in all_wiki_pages():
        text = p.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        title = fm.get("title", "").strip('"')
        if title:
            titles[title] = p
        aliases_raw = fm.get("aliases", "")
        if aliases_raw and aliases_raw not in ("[]", ""):
            for alias in re.findall(r'"([^"]+)"', aliases_raw):
                titles[alias] = p
                aliases.add(alias)
    return titles, aliases


def extract_wiki_links(text: str) -> list[str]:
    return re.findall(r"\[\[([^\]|]+?)(?:\|[^\]]+)?\]\]", text)

# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_scan(_args) -> None:
    """List raw files that have not been processed yet."""
    unprocessed = []
    for f in all_raw_files():
        text = f.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        processed = fm.get("processed", "").lower()
        if processed not in ("true", "yes"):
            unprocessed.append(f)

    if not unprocessed:
        print("✓ Todas as fontes raw já foram processadas.")
        return

    print(f"⚠ {len(unprocessed)} fonte(s) não processada(s):\n")
    for f in sorted(unprocessed):
        rel = f.relative_to(ROOT)
        print(f"  • {rel}")

    print(f"\nDiga ao agente: 'ingira as fontes pendentes' para processar.")


def cmd_build_index(_args) -> None:
    """Rebuild wiki/index.md from current wiki pages."""
    sections: dict[str, list[str]] = {sub: [] for sub in WIKI_SUBDIRS}

    for sub in WIKI_SUBDIRS:
        for p in sorted((WIKI / sub).glob("*.md")):
            text = p.read_text(encoding="utf-8")
            fm = parse_frontmatter(text)
            title = fm.get("title", "").strip('"') or p.stem
            tags_raw = fm.get("tags", "")
            status = fm.get("status", "").strip('"')
            source_count = fm.get("source_count", "0").strip()

            meta_parts = []
            if status:
                meta_parts.append(status)
            if source_count and source_count != "0":
                meta_parts.append(f"{source_count} fontes")
            meta = f" ({', '.join(meta_parts)})" if meta_parts else ""

            # Extract first non-frontmatter non-heading line as description
            description = ""
            in_fm = False
            fm_count = 0
            for line in text.splitlines():
                if line.strip() == "---":
                    fm_count += 1
                    in_fm = fm_count < 2
                    continue
                if in_fm:
                    continue
                line = line.strip()
                if line and not line.startswith("#") and not line.startswith(">"):
                    description = line[:80]
                    break

            wiki_link = f"[[{title}]]"
            entry = f"- {wiki_link}{meta}"
            if description:
                entry += f" — {description}"
            sections[sub].append(entry)

    total_pages = sum(len(v) for v in sections.values())
    source_count = sum(1 for _ in all_raw_files())
    processed_count = sum(
        1 for f in all_raw_files()
        if parse_frontmatter(f.read_text(encoding="utf-8")).get("processed", "").lower() in ("true", "yes")
    )
    today = date.today().isoformat()

    lines = [
        "---",
        'title: "Wiki Index"',
        "type: index",
        f"updated: {today}",
        "---",
        "",
        "# Wiki Index",
        "",
        "Índice mestre de todas as páginas do wiki. Atualizado automaticamente pelo agente a cada ingestão.",
        "",
        f"**Estatísticas:** {total_pages} página(s) | {processed_count}/{source_count} fontes processadas | Última atualização: {today}",
        "",
        "---",
        "",
    ]

    section_labels = {
        "entities": "Entidades",
        "concepts": "Conceitos",
        "decisions": "Decisões (ADRs)",
        "topics": "Tópicos",
        "projects": "Projetos",
        "prds": "PRDs",
        "stories": "Stories",
    }
    section_descriptions = {
        "entities": "Pessoas, sistemas, serviços, times, tecnologias.",
        "concepts": "Padrões técnicos, padrões da empresa, conceitos de engenharia.",
        "decisions": "Decisões arquiteturais e técnicas registradas.",
        "topics": "Sínteses, análises e visões gerais por tema.",
        "projects": "Projetos e iniciativas rastreadas.",
        "prds": "Product Requirements Documents gerados a partir de briefs.",
        "stories": "Histórias de desenvolvimento prontas para execução por agentes.",
    }

    for sub in WIKI_SUBDIRS:
        label = section_labels[sub]
        desc = section_descriptions[sub]
        lines.append(f"## {label}")
        lines.append("")
        lines.append(f"> {desc}")
        lines.append("")
        if sections[sub]:
            lines.extend(sections[sub])
        else:
            lines.append("*(vazio)*")
        lines.append("")
        lines.append("---")
        lines.append("")

    INDEX.write_text("\n".join(lines), encoding="utf-8")
    print(f"✓ Index reconstruído: {total_pages} página(s), {processed_count}/{source_count} fontes processadas.")


def cmd_search(args) -> None:
    """Full-text search across wiki pages."""
    if not args.query:
        print("Uso: python scripts/wiki_tool.py search <query>")
        sys.exit(1)

    query = " ".join(args.query).lower()
    terms = query.split()
    results = []

    for p in all_wiki_pages():
        text = p.read_text(encoding="utf-8")
        text_lower = text.lower()
        score = sum(text_lower.count(t) for t in terms)
        if score > 0:
            fm = parse_frontmatter(text)
            title = fm.get("title", "").strip('"') or p.stem
            # Find best matching excerpt
            idx = text_lower.find(terms[0])
            start = max(0, idx - 60)
            end = min(len(text), idx + 120)
            excerpt = text[start:end].replace("\n", " ").strip()
            results.append((score, title, p.relative_to(ROOT), excerpt))

    if not results:
        print(f"Nenhum resultado para '{query}'.")
        return

    results.sort(reverse=True)
    print(f"Resultados para '{query}' ({len(results)} página(s)):\n")
    for score, title, path, excerpt in results[:15]:
        print(f"  [{score}] {title}")
        print(f"       {path}")
        print(f"       ...{excerpt}...")
        print()


def cmd_lint(_args) -> None:
    """Health-check the wiki vault."""
    issues = []
    titles, alias_set = wiki_page_titles()
    valid_titles = set(titles.keys())

    for p in all_wiki_pages():
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(ROOT)

        # Check frontmatter
        fm = parse_frontmatter(text)
        required = ["title", "type", "tags"]
        for field in required:
            if field not in fm or not fm[field] or fm[field] in ("", "[]", '""'):
                issues.append(f"[frontmatter] {rel}: campo obrigatório ausente ou vazio: '{field}'")

        # Check broken wiki links (skip links inside code spans/blocks)
        # Strip fenced code blocks and inline code before extracting links
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        stripped = re.sub(r"`[^`]+`", "", stripped)
        links = extract_wiki_links(stripped)
        skip = {"", "ADR-NNN: ", "Título da Página", "..."}
        for link in links:
            if link not in valid_titles and link not in skip:
                issues.append(f"[broken-link] {rel}: link [[{link}]] não resolve para nenhuma página")

    # Check orphan pages (no inbound links) — skip aliases, they won't have inbound links
    canonical_titles = {t for t in valid_titles if t not in alias_set}
    inbound: dict[str, int] = {t: 0 for t in canonical_titles}
    for p in all_wiki_pages():
        text = p.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        current_title = fm.get("title", "").strip('"')
        stripped = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        stripped = re.sub(r"`[^`]+`", "", stripped)
        for link in extract_wiki_links(stripped):
            resolved = link
            if resolved in alias_set:
                # resolve alias to canonical title
                alias_path = titles[resolved]
                alias_fm = parse_frontmatter(alias_path.read_text(encoding="utf-8"))
                resolved = alias_fm.get("title", "").strip('"')
            if resolved in inbound and resolved != current_title:
                inbound[resolved] += 1

    for title, count in inbound.items():
        if count == 0 and title:
            path = titles[title].relative_to(ROOT)
            issues.append(f"[orphan] {path}: página '{title}' não tem nenhum inbound link")

    # Check unprocessed raw files
    for f in all_raw_files():
        fm = parse_frontmatter(f.read_text(encoding="utf-8"))
        if fm.get("processed", "").lower() not in ("true", "yes"):
            issues.append(f"[unprocessed] {f.relative_to(ROOT)}: fonte raw não processada")

    if not issues:
        print("✓ Vault saudável — nenhum issue encontrado.")
        return

    print(f"⚠ {len(issues)} issue(s) encontrado(s):\n")
    categories = {}
    for issue in issues:
        cat = issue.split("]")[0].lstrip("[")
        categories.setdefault(cat, []).append(issue)

    for cat, cat_issues in sorted(categories.items()):
        print(f"  [{cat}] — {len(cat_issues)} issue(s):")
        for i in cat_issues[:10]:
            print(f"    • {i[len(cat)+3:]}")
        if len(cat_issues) > 10:
            print(f"    ... e mais {len(cat_issues)-10}")
        print()


def cmd_audit(args) -> None:
    """Full structure audit. --next-adr/--next-prd/--next-story print the next available number."""
    if getattr(args, "next_adr", False):
        adr_dir = WIKI / "decisions"
        numbers = []
        for f in adr_dir.glob("adr-*.md"):
            m = re.match(r"adr-(\d+)", f.stem)
            if m:
                numbers.append(int(m.group(1)))
        next_num = max(numbers) + 1 if numbers else 1
        print(f"ADR-{next_num:03d}")
        return

    if getattr(args, "next_prd", False):
        prd_dir = WIKI / "prds"
        numbers = []
        for f in prd_dir.glob("prd-*.md"):
            m = re.match(r"prd-(\d+)", f.stem)
            if m:
                numbers.append(int(m.group(1)))
        # also check raw/briefs for brief numbers to align
        brief_numbers = []
        for f in (RAW / "briefs").glob("brief-*.md"):
            m = re.match(r"brief-(\d+)", f.stem)
            if m:
                brief_numbers.append(int(m.group(1)))
        next_num = max(numbers + brief_numbers) + 1 if (numbers or brief_numbers) else 1
        print(f"PRD-{next_num:03d}")
        return

    if getattr(args, "next_story", False):
        story_dir = WIKI / "stories"
        numbers = []
        for f in story_dir.glob("story-*.md"):
            m = re.match(r"story-(\d+)", f.stem)
            if m:
                numbers.append(int(m.group(1)))
        next_num = max(numbers) + 1 if numbers else 1
        print(f"STORY-{next_num:03d}")
        return

    pages = all_wiki_pages()
    raw_files = all_raw_files()
    processed = sum(
        1 for f in raw_files
        if parse_frontmatter(f.read_text(encoding="utf-8")).get("processed", "").lower() in ("true", "yes")
    )

    print("=== Auditoria do Vault ===\n")
    print(f"Páginas wiki: {len(pages)}")
    for sub in WIKI_SUBDIRS:
        count = len(list((WIKI / sub).glob("*.md")))
        print(f"  {sub}/: {count}")

    print(f"\nFontes raw: {len(raw_files)} ({processed} processadas, {len(raw_files)-processed} pendentes)")
    for sub in RAW_SUBDIRS:
        count = len(list((RAW / sub).glob("**/*.md")))
        if count:
            print(f"  {sub}/: {count}")

    # Template usage check
    print("\nTemplates disponíveis:")
    for t in sorted((SCHEMA / "templates").glob("*.md")):
        print(f"  ✓ {t.name}")

    print("\nArquivos de schema:")
    for f in sorted(SCHEMA.glob("*.md")):
        print(f"  ✓ {f.name}")

    print(f"\nLog: {LOG.exists()} | Index: {INDEX.exists()}")
    print("\nPara health-check completo: python scripts/wiki_tool.py lint")


def cmd_stats(_args) -> None:
    """Print vault statistics."""
    pages = all_wiki_pages()
    raw_files = all_raw_files()
    processed = sum(
        1 for f in raw_files
        if parse_frontmatter(f.read_text(encoding="utf-8")).get("processed", "").lower() in ("true", "yes")
    )

    total_words = 0
    for p in pages:
        text = p.read_text(encoding="utf-8")
        # Remove frontmatter
        if text.startswith("---"):
            end = text.find("\n---", 3)
            if end != -1:
                text = text[end+4:]
        total_words += len(text.split())

    total_links = 0
    for p in pages:
        total_links += len(extract_wiki_links(p.read_text(encoding="utf-8")))

    print("=== Estatísticas do Vault ===\n")
    print(f"Páginas wiki:       {len(pages)}")
    print(f"  entities/:        {len(list((WIKI/'entities').glob('*.md')))}")
    print(f"  concepts/:        {len(list((WIKI/'concepts').glob('*.md')))}")
    print(f"  decisions/:       {len(list((WIKI/'decisions').glob('*.md')))}")
    print(f"  topics/:          {len(list((WIKI/'topics').glob('*.md')))}")
    print(f"  projects/:        {len(list((WIKI/'projects').glob('*.md')))}")
    print(f"\nFontes raw:         {len(raw_files)}")
    print(f"  Processadas:      {processed}")
    print(f"  Pendentes:        {len(raw_files) - processed}")
    print(f"\nTotal de palavras:  {total_words:,}")
    print(f"Total de links:     {total_links:,}")
    avg_links = total_links / len(pages) if pages else 0
    print(f"Média links/página: {avg_links:.1f}")


def cmd_log(args) -> None:
    """Display recent log entries."""
    if not LOG.exists():
        print("Log não encontrado.")
        return

    text = LOG.read_text(encoding="utf-8")
    entries = re.findall(r"(## \[.*?)(?=## \[|\Z)", text, re.DOTALL)

    last_n = getattr(args, "last", None) or 10
    try:
        last_n = int(last_n)
    except (TypeError, ValueError):
        last_n = 10

    recent = entries[-last_n:]
    if not recent:
        print("Nenhuma entrada no log ainda.")
        return

    for entry in recent:
        print(entry.strip())
        print()

def _last_workday(ref: date) -> date:
    """Return the most recent workday before ref (skips weekends)."""
    d = ref - timedelta(days=1)
    while d.weekday() >= 5:  # 5=Saturday, 6=Sunday
        d -= timedelta(days=1)
    return d


def _extract_section(text: str, heading: str) -> list[str]:
    """Extract bullet items from a markdown section identified by heading."""
    pattern = rf"##\s+{re.escape(heading)}\s*\n(.*?)(?=\n##\s|\Z)"
    match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)
    if not match:
        return []
    block = match.group(1)
    items = []
    for line in block.splitlines():
        line = line.strip()
        if line.startswith(("- ", "* ", "+ ")):
            item = line[2:].strip()
            if item and item.lower() not in ("(nenhum)", "nenhum"):
                items.append(item)
        elif line.startswith(">"):
            pass  # skip blockquote template hints
    return items


def cmd_daily(_args) -> None:
    """Print a formatted standup summary from today's and yesterday's daily log files."""
    today = date.today()
    yesterday = _last_workday(today)

    today_file = DAILY / f"{today.isoformat()}.md"
    yesterday_file = DAILY / f"{yesterday.isoformat()}.md"

    print(f"=== Status para Daily Standup — {today.isoformat()} ===\n")

    # Yesterday: "O que fiz"
    print(f"📅 ONTEM ({yesterday.isoformat()})")
    if yesterday_file.exists():
        text = yesterday_file.read_text(encoding="utf-8")
        items = _extract_section(text, "O que fiz")
        if items:
            for item in items:
                print(f"  • {item}")
        else:
            print("  (sem itens registrados)")
    else:
        print(f"  ⚠ Arquivo não encontrado: raw/daily/{yesterday.isoformat()}.md")

    print()

    # Today: "O que farei hoje"
    print(f"📋 HOJE ({today.isoformat()})")
    if today_file.exists():
        text = today_file.read_text(encoding="utf-8")
        items = _extract_section(text, "O que farei hoje")
        if items:
            for item in items:
                print(f"  • {item}")
        else:
            print("  (sem itens registrados)")
    else:
        print(f"  ⚠ Arquivo não encontrado: raw/daily/{today.isoformat()}.md")
        print(f"  Crie com: cp schema/templates/daily.md raw/daily/{today.isoformat()}.md")

    print()

    # Impedimentos de hoje
    if today_file.exists():
        text = today_file.read_text(encoding="utf-8")
        bloqueios = _extract_section(text, "Impedimentos")
        if bloqueios:
            print("⚠ IMPEDIMENTOS")
            for b in bloqueios:
                print(f"  • {b}")
            print()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="wiki_tool — CLI para operações no vault LLM Wiki",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("scan", help="Lista fontes raw não processadas")
    sub.add_parser("build-index", help="Reconstrói wiki/index.md")

    p_search = sub.add_parser("search", help="Busca full-text no wiki")
    p_search.add_argument("query", nargs="+", help="Termos de busca")

    sub.add_parser("lint", help="Health-check do vault")

    p_audit = sub.add_parser("audit", help="Auditoria de estrutura")
    p_audit.add_argument("--next-adr", action="store_true", help="Imprime próximo número ADR disponível")
    p_audit.add_argument("--next-prd", action="store_true", help="Imprime próximo número PRD disponível")
    p_audit.add_argument("--next-story", action="store_true", help="Imprime próximo número STORY disponível")

    sub.add_parser("stats", help="Estatísticas do vault")

    p_log = sub.add_parser("log", help="Exibe entradas do log")
    p_log.add_argument("--last", type=int, default=10, metavar="N", help="Exibir últimas N entradas (padrão: 10)")

    sub.add_parser("daily", help="Sumário de standup: o que fiz ontem + o que farei hoje")

    args = parser.parse_args()

    commands = {
        "scan": cmd_scan,
        "build-index": cmd_build_index,
        "search": cmd_search,
        "lint": cmd_lint,
        "audit": cmd_audit,
        "stats": cmd_stats,
        "log": cmd_log,
        "daily": cmd_daily,
    }

    if args.command not in commands:
        parser.print_help()
        sys.exit(0)

    commands[args.command](args)


if __name__ == "__main__":
    main()
