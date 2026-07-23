#!/usr/bin/env python3
"""Fail when a skill repository contains common sensitive files or identifiers."""

from __future__ import annotations

import re
import sys
from pathlib import Path


IGNORED_DIRS = {".git", "node_modules", ".next", "dist", "build", "__pycache__"}
BLOCKED_NAMES = {".env", ".env.local", ".env.production", "dump.sql"}
BLOCKED_SUFFIXES = {".xlsx", ".xls", ".csv", ".tsv", ".sqlite", ".db", ".bak"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".js", ".ts", ".tsx"}
PATTERNS = {
    "Singapore identifier": re.compile(r"\b[STFGM]\d{7}[A-Z]\b", re.IGNORECASE),
    "database URL": re.compile(r"\b(?:postgres(?:ql)?|mysql|mongodb)://[^\s]+", re.IGNORECASE),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if path.is_file() and not any(part in IGNORED_DIRS for part in path.parts):
            yield path


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    findings: list[str] = []

    for path in iter_files(root):
        relative = path.relative_to(root)
        if path.name.lower() in BLOCKED_NAMES or path.suffix.lower() in BLOCKED_SUFFIXES:
            findings.append(f"blocked file: {relative}")
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(f"unreviewed binary file: {relative}")
            continue
        for label, pattern in PATTERNS.items():
            if pattern.search(content):
                findings.append(f"{label}: {relative}")

    if findings:
        print("Public safety check failed:")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print(f"Public safety check passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
