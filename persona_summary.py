#!/usr/bin/env python3
"""persona_summary.py — Terminal summary of persona-research.md

Parses the companion research brief and prints concise, terminal-friendly
summaries. Stdlib only.

Usage:
    persona_summary.py                          # full concise summary
    persona_summary.py --section principles     # principles only
    persona_summary.py --section frameworks     # frameworks only
    persona_summary.py --section tools          # tools only
    persona_summary.py --section pitfalls       # pitfalls only
    persona_summary.py --tools-table            # pretty tool landscape
    persona_summary.py --json                   # machine-readable dump
    persona_summary.py --file PATH              # override research path
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import textwrap
from pathlib import Path

DEFAULT_RESEARCH = Path(__file__).resolve().parent / "persona-research.md"

# ---------- parsing ----------------------------------------------------------

H2_RE = re.compile(r"^##\s+(.+?)\s*$")
H3_RE = re.compile(r"^###\s+(.+?)\s*$")
TABLE_ROW_RE = re.compile(r"^\s*\|(.+)\|\s*$")
BULLET_RE = re.compile(r"^\s*[-*]\s+(.+?)\s*$")


def _strip_md(text: str) -> str:
    """Strip inline markdown emphasis / links for terminal display."""
    # links: [label](url) -> label
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
    # bold / italic
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    return text.strip()


def _split_row(line: str) -> list[str]:
    m = TABLE_ROW_RE.match(line)
    if not m:
        return []
    return [c.strip() for c in m.group(1).split("|")]


def parse_research(path: Path) -> dict:
    """Parse the markdown into a structured dict keyed by top-level section."""
    if not path.exists():
        raise FileNotFoundError(f"research file not found: {path}")

    lines = path.read_text(encoding="utf-8").splitlines()

    sections: dict[str, dict] = {}
    cur_h2: str | None = None
    cur_h3: str | None = None

    def ensure_h2(name: str) -> dict:
        sections.setdefault(
            name,
            {"title": name, "intro": [], "subsections": {}, "tables": [], "bullets": []},
        )
        return sections[name]

    def ensure_h3(h2: str, name: str) -> dict:
        s = ensure_h2(h2)
        s["subsections"].setdefault(
            name, {"title": name, "bullets": [], "paragraphs": [], "tables": []}
        )
        return s["subsections"][name]

    i = 0
    while i < len(lines):
        line = lines[i]

        m2 = H2_RE.match(line)
        if m2:
            cur_h2 = m2.group(1)
            cur_h3 = None
            ensure_h2(cur_h2)
            i += 1
            continue

        m3 = H3_RE.match(line)
        if m3 and cur_h2:
            cur_h3 = m3.group(1)
            ensure_h3(cur_h2, cur_h3)
            i += 1
            continue

        # table?
        if cur_h2 and TABLE_ROW_RE.match(line):
            tbl_lines = []
            while i < len(lines) and TABLE_ROW_RE.match(lines[i]):
                tbl_lines.append(lines[i])
                i += 1
            rows = [_split_row(l) for l in tbl_lines if _split_row(l)]
            # drop separator row (---)
            rows = [r for r in rows if not all(set(c) <= set("-: ") for c in r)]
            if rows:
                header, *body = rows
                table = {"header": [_strip_md(c) for c in header],
                         "rows": [[_strip_md(c) for c in r] for r in body]}
                if cur_h3:
                    ensure_h3(cur_h2, cur_h3)["tables"].append(table)
                else:
                    ensure_h2(cur_h2)["tables"].append(table)
            continue

        mb = BULLET_RE.match(line)
        if mb and cur_h2:
            bullet = _strip_md(mb.group(1))
            # collect indented continuation bullets naively into a single string
            if cur_h3:
                ensure_h3(cur_h2, cur_h3)["bullets"].append(bullet)
            else:
                ensure_h2(cur_h2)["bullets"].append(bullet)
            i += 1
            continue

        # paragraph text (non-empty, non-meta)
        stripped = line.strip()
        if cur_h2 and stripped and not stripped.startswith("---"):
            text = _strip_md(stripped)
            if cur_h3:
                ensure_h3(cur_h2, cur_h3)["paragraphs"].append(text)
            else:
                ensure_h2(cur_h2)["intro"].append(text)
        i += 1

    return sections


# ---------- section mapping --------------------------------------------------

SECTION_MAP = {
    "principles": "1. Core Principles of Persona Design",
    "frameworks": "2. Common Frameworks & Templates",
    "tools":      "3. Human-Facing Tools & Platforms",
    "pitfalls":   "4. Pitfalls to Avoid",
}


def _find(sections: dict, key: str) -> dict | None:
    target = SECTION_MAP[key]
    for name, data in sections.items():
        if name.strip().lower().startswith(target.lower()[:6]) and target.split(". ",1)[1].lower() in name.lower():
            return data
    # fallback: exact match
    return sections.get(target)


# ---------- rendering --------------------------------------------------------

def term_width(default: int = 100) -> int:
    try:
        return min(max(os.get_terminal_size().columns, 60), 140)
    except OSError:
        return default


def rule(char: str = "─", width: int | None = None) -> str:
    return char * (width or term_width())


def header(title: str) -> str:
    w = term_width()
    return f"\n{rule('━', w)}\n  {title}\n{rule('━', w)}"


def subheader(title: str) -> str:
    return f"\n▸ {title}\n{rule('·', min(len(title) + 2, term_width()))}"


def wrap_bullet(text: str, indent: str = "  • ", cont: str = "    ") -> str:
    width = term_width()
    return textwrap.fill(text, width=width, initial_indent=indent,
                         subsequent_indent=cont, break_long_words=False,
                         break_on_hyphens=False)


def render_principles(data: dict) -> str:
    out = [header("CORE PRINCIPLES")]
    for name, sub in data["subsections"].items():
        out.append(subheader(name))
        # take up to 6 most informative bullets
        bullets = [b for b in sub["bullets"] if not b.startswith("http")]
        for b in bullets[:6]:
            out.append(wrap_bullet(b))
    return "\n".join(out)


def render_frameworks(data: dict) -> str:
    out = [header("FRAMEWORKS & TEMPLATES")]
    tables = data["tables"] + [t for s in data["subsections"].values() for t in s["tables"]]
    if tables:
        tbl = tables[0]
        # Render compact: Framework | Core Idea | Best Use
        hdr = tbl["header"]
        idx = {h: i for i, h in enumerate(hdr)}
        for row in tbl["rows"]:
            fw = row[idx.get("Framework", 0)]
            idea = row[idx.get("Core Idea", 2)] if len(row) > 2 else ""
            use = row[idx.get("Best Use", 3)] if len(row) > 3 else ""
            out.append(f"\n  ◆ {fw}")
            out.append(wrap_bullet(f"{idea}", indent="      ", cont="      "))
            if use:
                out.append(wrap_bullet(f"best for: {use}", indent="      → ", cont="        "))
    # intro bullets
    extra = [b for b in data["bullets"] if not b.startswith("http")]
    if extra:
        out.append(subheader("key references"))
        for b in extra[:5]:
            out.append(wrap_bullet(b))
    return "\n".join(out)


def render_tools(data: dict, as_table: bool = False) -> str:
    tables = [t for s in data["subsections"].values() for t in s["tables"]] + data["tables"]
    tool_tbl = tables[0] if tables else {"header": [], "rows": []}
    if as_table:
        return render_tools_table(tool_tbl)

    out = [header("HUMAN-FACING TOOLS & PLATFORMS")]
    hdr = tool_tbl["header"]
    idx = {h: i for i, h in enumerate(hdr)}
    for row in tool_tbl["rows"]:
        name = row[idx.get("Tool", 1)] if "Tool" in idx else row[1] if len(row) > 1 else "?"
        cat = row[idx.get("Category", 2)] if "Category" in idx else ""
        ai = row[idx.get("AI vs Manual", 3)] if "AI vs Manual" in idx else ""
        best = row[idx.get("Best for", 6)] if "Best for" in idx else ""
        out.append(f"  ◆ {name}  [{cat}; {ai}]")
        if best:
            out.append(wrap_bullet(best, indent="      → ", cont="        "))
    # splits + warning
    for sub_name, sub in data["subsections"].items():
        if "AI" in sub_name or "warning" in sub_name.lower() or "collision" in sub_name.lower():
            out.append(subheader(sub_name))
            for b in sub["bullets"][:6]:
                out.append(wrap_bullet(b))
            for p in sub["paragraphs"][:3]:
                out.append(wrap_bullet(p))
    return "\n".join(out)


def render_tools_table(tbl: dict) -> str:
    hdr = tbl["header"]
    rows = tbl["rows"]
    # Choose compact columns
    want = ["#", "Tool", "Category", "AI vs Manual", "Free tier", "Entry paid", "Best for"]
    keep = [i for i, h in enumerate(hdr) if h in want]
    if not keep:
        keep = list(range(min(len(hdr), 7)))

    def proj(row):
        return [row[i] if i < len(row) else "" for i in keep]

    proj_hdr = proj(hdr)
    proj_rows = [proj(r) for r in rows]

    widths = [len(h) for h in proj_hdr]
    for r in proj_rows:
        for i, c in enumerate(r):
            widths[i] = max(widths[i], min(len(c), 30))

    def fmt(row):
        return "  " + " │ ".join(
            (c if len(c) <= widths[i] else c[: widths[i] - 1] + "…").ljust(widths[i])
            for i, c in enumerate(row)
        )

    sep = "  " + "─┼─".join("─" * w for w in widths)
    lines = [header("TOOL LANDSCAPE"), fmt(proj_hdr), sep]
    lines += [fmt(r) for r in proj_rows]
    return "\n".join(lines)


def render_pitfalls(data: dict) -> str:
    out = [header("PITFALLS TO AVOID")]
    for name, sub in data["subsections"].items():
        out.append(subheader(name))
        bullets = [b for b in sub["bullets"] if not b.startswith("http")]
        for b in bullets[:6]:
            # drop trailing source URLs already stripped; compress
            out.append(wrap_bullet(b))
    return "\n".join(out)


def render_full(sections: dict) -> str:
    parts = []
    for key in ("principles", "frameworks", "tools", "pitfalls"):
        data = _find(sections, key)
        if not data:
            continue
        if key == "principles":
            parts.append(render_principles(data))
        elif key == "frameworks":
            parts.append(render_frameworks(data))
        elif key == "tools":
            parts.append(render_tools(data))
        elif key == "pitfalls":
            parts.append(render_pitfalls(data))
    return "\n".join(parts) + "\n"


# ---------- cli --------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Summarize persona-research.md")
    p.add_argument("--section", choices=list(SECTION_MAP.keys()),
                   help="print only one section")
    p.add_argument("--tools-table", action="store_true",
                   help="pretty-print tool landscape as a table")
    p.add_argument("--json", action="store_true",
                   help="emit machine-readable JSON of the parsed research")
    p.add_argument("--file", type=Path, default=DEFAULT_RESEARCH,
                   help=f"research markdown path (default: {DEFAULT_RESEARCH})")
    args = p.parse_args(argv)

    try:
        sections = parse_research(args.file)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(sections, indent=2, ensure_ascii=False))
        return 0

    if args.tools_table:
        data = _find(sections, "tools")
        if not data:
            print("tools section not found", file=sys.stderr)
            return 1
        tables = [t for s in data["subsections"].values() for t in s["tables"]] + data["tables"]
        if not tables:
            print("no tool table found", file=sys.stderr)
            return 1
        print(render_tools_table(tables[0]))
        return 0

    if args.section:
        data = _find(sections, args.section)
        if not data:
            print(f"section not found: {args.section}", file=sys.stderr)
            return 1
        renderer = {
            "principles": render_principles,
            "frameworks": render_frameworks,
            "tools": render_tools,
            "pitfalls": render_pitfalls,
        }[args.section]
        print(renderer(data))
        return 0

    print(render_full(sections))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
