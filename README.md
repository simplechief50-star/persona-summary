# persona-summary

Terminal-friendly summarizer for `persona-research.md` — a research brief on
AI persona design (principles, frameworks, tools, pitfalls).

`persona_summary.py` parses the companion markdown file and prints concise
sections to your terminal. Stdlib only — no dependencies.

## Usage

    # Full concise summary (default)
    ./persona_summary.py

    # A single section
    ./persona_summary.py --section principles
    ./persona_summary.py --section frameworks
    ./persona_summary.py --section tools
    ./persona_summary.py --section pitfalls

    # Pretty-printed tool landscape table
    ./persona_summary.py --tools-table

    # Machine-readable JSON dump of the parsed brief
    ./persona_summary.py --json

    # Point at a different research file
    ./persona_summary.py --file /path/to/other-research.md

## Files

- `persona_summary.py` — the CLI script
- `persona-research.md` — the research brief it parses

## Requirements

Python 3.8+. No third-party packages.
