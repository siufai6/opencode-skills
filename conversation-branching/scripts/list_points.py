#!/usr/bin/env python3
"""
List all saved conversation checkpoints.

Usage:
    list_points.py
"""

import sys
from pathlib import Path

CHECKPOINT_DIR = Path.home() / ".config" / "opencode" / "conversation-points"


def list_points():
    if not CHECKPOINT_DIR.exists():
        print("No checkpoints saved yet.")
        return

    checkpoints = sorted(CHECKPOINT_DIR.glob("*.md"))

    if not checkpoints:
        print("No checkpoints saved yet.")
        return

    print(f"Saved checkpoints ({len(checkpoints)}):")
    for cp in checkpoints:
        name = cp.stem
        content = cp.read_text()
        # Extract summary from first few lines
        summary = ""
        for line in content.split("\n"):
            if line.startswith("- **Summary**:"):
                summary = line.replace("- **Summary**:", "").strip()
                break
        created = ""
        for line in content.split("\n"):
            if line.startswith("- **Created**:"):
                created = line.replace("- **Created**:", "").strip()
                break
        print(f"  {name:20s} | {created} | {summary}")


def main():
    list_points()


if __name__ == "__main__":
    main()
