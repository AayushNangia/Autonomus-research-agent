#!/usr/bin/env python3
"""CLI: autonomous research agent — web + Wikipedia, ReAct, structured report."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.research_agent import extract_report, run_research


def main() -> int:
    p = argparse.ArgumentParser(
        description="LangChain ReAct research agent (web search + Wikipedia)."
    )
    p.add_argument("topic", nargs="?", help="Research topic")
    p.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Write report Markdown to this file",
    )
    args = p.parse_args()
    topic = args.topic
    if not topic:
        topic = input("Enter research topic: ").strip()
    if not topic:
        print("Error: no topic provided.", file=sys.stderr)
        return 1
    try:
        result = run_research(topic)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    report = extract_report(result)
    print(report)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(report, encoding="utf-8")
        print(f"\n[Saved to {args.output}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
