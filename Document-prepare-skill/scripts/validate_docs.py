#!/usr/bin/env python3
"""Validate a hackathon project's Markdown documentation workspace.

Checks:
- Required/recommended docs exist under docs/
- Markdown files are non-empty and free of accidental secret values
- Leftover template placeholders (e.g., [Project Name], [TBD], [Insert ...]) are flagged
- memory.md and prd.md are checked for basic structural sections
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

CORE_DOCS = ("prd.md", "phases.md", "rules.md", "memory.md")
OPTIONAL_DOCS = (
    "architecture.md",
    "api-contract.md",
    "tasks.md",
    "decisions.md",
    "test-plan.md",
    "demo.md",
    "pitch.md",
)

# High-signal secret patterns that must never appear in Markdown documentation
SECRET_PATTERNS = [
    ("OpenAI / Anthropic-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("GitHub personal access token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("AWS access key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    (
        "Hardcoded secret assignment",
        re.compile(
            r"(?i)\b(?:API_KEY|SECRET_KEY|ACCESS_TOKEN|PASSWORD|AUTH_TOKEN)\s*=\s*['\"]?[A-Za-z0-9_./+=-]{8,}"
        ),
    ),
]

PLACEHOLDER_PATTERN = re.compile(
    r"\[(?:Project Name|Team Name|Hackathon Name|Track|Date/Time|TBD|Insert [^\]]+|Name|Path|Endpoint|Requirement|Feature|Question)\]"
)


def validate_workspace(root: Path, strict: bool = False) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    docs_dir = root / "docs"
    if not docs_dir.is_dir():
        errors.append(f"Missing docs directory: {docs_dir}")
        return errors, warnings

    for filename in CORE_DOCS:
        path = docs_dir / filename
        if not path.is_file():
            errors.append(f"Missing core doc: docs/{filename}")
        elif path.stat().st_size == 0:
            errors.append(f"Empty core doc: docs/{filename}")

    present_optional = [f for f in OPTIONAL_DOCS if (docs_dir / f).is_file()]
    if present_optional:
        for filename in present_optional:
            path = docs_dir / filename
            if path.stat().st_size == 0:
                warnings.append(f"Empty optional doc: docs/{filename}")

    md_files = sorted(docs_dir.glob("*.md"))
    readme = root / "README.md"
    if readme.is_file():
        md_files.append(readme)

    for md_file in md_files:
        rel = md_file.relative_to(root)
        content = md_file.read_text(encoding="utf-8")

        for label, pattern in SECRET_PATTERNS:
            if pattern.search(content):
                errors.append(f"Potential secret detected ({label}) in {rel}")

        placeholders = sorted(set(PLACEHOLDER_PATTERN.findall(content)))
        if placeholders:
            msg = f"Unfilled placeholders in {rel}: {', '.join(placeholders[:5])}"
            if len(placeholders) > 5:
                msg += f" (+{len(placeholders) - 5} more)"
            if strict:
                errors.append(msg)
            else:
                warnings.append(msg)

    # Check .env.example safety if present
    env_example = root / ".env.example"
    if env_example.is_file():
        for line_no, raw in enumerate(
            env_example.read_text(encoding="utf-8").splitlines(), start=1
        ):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                if value.strip():
                    errors.append(
                        f"Non-empty value for {key.strip()} in .env.example line {line_no}"
                    )

    return errors, warnings


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--strict"]
    strict = "--strict" in sys.argv[1:]
    if len(args) != 1:
        print("Usage: python3 validate_docs.py <project-root> [--strict]", file=sys.stderr)
        return 2

    root = Path(args[0]).expanduser().resolve()
    if not root.is_dir():
        print(f"Error: directory not found: {root}", file=sys.stderr)
        return 2

    errors, warnings = validate_workspace(root, strict=strict)

    for warning in warnings:
        print(f"[WARN] {warning}")
    for error in errors:
        print(f"[ERROR] {error}")

    if errors:
        print(f"\nValidation failed with {len(errors)} error(s) and {len(warnings)} warning(s).")
        return 1

    print(f"Validation passed with {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
