#!/usr/bin/env python3
"""
Save a conversation checkpoint.

Usage:
    save_point.py <name> --summary "<summary>" --decisions "<d1>|<d2>|..." --questions "<q1>|<q2>|..." --paths "<p1>|<p2>|..." --next "<next step>"

All fields except --summary are optional.
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path


CHECKPOINT_DIR = Path.home() / ".config" / "opencode" / "conversation-points"


def save_point(name, summary, decisions=None, questions=None, paths=None, next_step=None):
    CHECKPOINT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        f"# Checkpoint: {name}",
        f"- **Created**: {timestamp}",
        f"- **Summary**: {summary}",
    ]

    if decisions:
        lines.append("- **Key decisions**:")
        for d in decisions:
            lines.append(f"  - {d}")

    if questions:
        lines.append("- **Open questions**:")
        for q in questions:
            lines.append(f"  - {q}")

    if paths:
        lines.append("- **Files/paths referenced**:")
        for p in paths:
            lines.append(f"  - {p}")

    if next_step:
        lines.append(f"- **Next step**: {next_step}")

    lines.append("")

    file_path = CHECKPOINT_DIR / f"{name}.md"
    file_path.write_text("\n".join(lines))
    return file_path


def main():
    parser = argparse.ArgumentParser(description="Save a conversation checkpoint")
    parser.add_argument("name", help="Checkpoint name (short, memorable)")
    parser.add_argument("--summary", required=True, help="Brief description of current state")
    parser.add_argument("--decisions", default="", help="Key decisions, pipe-separated")
    parser.add_argument("--questions", default="", help="Open questions, pipe-separated")
    parser.add_argument("--paths", default="", help="Relevant file paths, pipe-separated")
    parser.add_argument("--next", default=None, dest="next_step", help="What was about to happen")

    args = parser.parse_args()

    decisions = [d.strip() for d in args.decisions.split("|") if d.strip()] if args.decisions else None
    questions = [q.strip() for q in args.questions.split("|") if q.strip()] if args.questions else None
    paths = [p.strip() for p in args.paths.split("|") if p.strip()] if args.paths else None

    file_path = save_point(
        name=args.name,
        summary=args.summary,
        decisions=decisions,
        questions=questions,
        paths=paths,
        next_step=args.next_step,
    )

    print(f"Checkpoint '{args.name}' saved to {file_path}")


if __name__ == "__main__":
    main()
