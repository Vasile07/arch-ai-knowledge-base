"""Check the structure of the knowledge base documents.

Usage:
    python scripts/check_docs.py [--root PATH]

Checks (see CODING_STYLE.md, section 8):
  1. Structure of every document in a category folder.
  2. The Contents list in README.md matches the documents.
  3. Relative links in all Markdown files point to files that exist.

Exit code 0 if every check passes, 1 otherwise. Uses only the standard library.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# Required "##" sections per category, in order. Keep in sync with CODING_STYLE.md, section 3.
REQUIRED = {
    "Architecture Patterns": [
        "Overview", "Core Principles", "Architecture", "Advantages", "Disadvantages",
        "Suitable When", "Avoid When", "SaaS Considerations", "Quality Attributes",
        "Common Technologies", "Best Practices", "Related Patterns",
        "Related Quality Attributes", "Summary",
    ],
    "SaaS Concepts": [
        "Overview", "Core Principles", "SaaS Considerations", "Quality Attributes",
        "Common Technologies", "Best Practices", "Common Challenges", "Related Concepts",
        "Related Quality Attributes", "Summary",
    ],
    "Technologies": [
        "Overview", "Core Principles", "SaaS Considerations", "Quality Attributes",
        "Advantages", "Disadvantages", "Common Technologies", "Best Practices",
        "Common Challenges", "Alternatives", "Related Concepts",
        "Related Quality Attributes", "Summary",
    ],
    "Quality Attributes": [
        "Overview", "Core Principles", "SaaS Considerations", "Quality Attribute Trade-offs",
        "Common Technologies", "Best Practices", "Common Challenges", "Related Concepts",
        "Related Quality Attributes", "Summary",
    ],
    "ADR Templates": [
        "Overview", "Status", "Context", "Decision Drivers", "Considered Options",
        "Comparison of Alternatives", "Decision", "Rationale", "Consequences", "Risks",
        "Mitigation Strategies", "Impact on Quality Attributes", "Related Technologies",
        "Related Architectural Patterns", "Review Date", "References", "Summary",
    ],
}
H1_COUNT = {"ADR Templates": 2}  # every other category has exactly one "#" title
ROOT_DOCS = {"README.md", "ARCHITECTURE.md", "CODING_STYLE.md", "AGENTS.md"}
ALLOWED_MD_DIRS = {".github", "scripts"}
SKIP_DIRS = {".git", "node_modules"}

HEADING_RE = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*$")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
REF_DEF_RE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.\-]*:")

Problem = tuple  # (relative path, line number or None, message)


def read_lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


def iter_outside_fences(lines: list[str]):
    """Yield (line number, line) for lines that are not inside a fenced code block."""
    fence = None
    for number, line in enumerate(lines, start=1):
        match = FENCE_RE.match(line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker[0], len(marker)
            elif marker[0] == fence[0] and len(marker) >= fence[1]:
                fence = None
            continue
        if fence is None:
            yield number, line


def headings_of(lines: list[str]) -> list[tuple[int, str, int]]:
    """Return (level, title, line number) of every heading outside code blocks."""
    result = []
    for number, line in iter_outside_fences(lines):
        match = HEADING_RE.match(line)
        if match:
            result.append((len(match.group(1)), match.group(2), number))
    return result


def markdown_files(root: Path) -> list[Path]:
    return sorted(
        p for p in root.rglob("*.md")
        if not any(part in SKIP_DIRS for part in p.relative_to(root).parts)
    )


def rel(root: Path, path: Path) -> str:
    return path.relative_to(root).as_posix()


# ---------------------------------------------------------------- 1. structure

def find_documents(root: Path, problems: list[Problem]) -> list[tuple[str, Path]]:
    documents = []
    for category in REQUIRED:
        folder = root / category
        if not folder.is_dir():
            problems.append((category, None, "category folder is missing"))
            continue
        for entry in sorted(folder.iterdir()):
            if entry.is_dir():
                problems.append((rel(root, entry), None, "nested folders are not allowed"))
            elif entry.suffix.lower() == ".md":
                documents.append((category, entry))
    # Markdown files that are in neither a category folder nor a known repository-level place.
    for path in markdown_files(root):
        parts = path.relative_to(root).parts
        if len(parts) == 1:
            if parts[0] not in ROOT_DOCS:
                problems.append((rel(root, path), None, "unknown Markdown file in the repository root; "
                                 "documents belong in a category folder"))
        elif parts[0] not in REQUIRED and parts[0] not in ALLOWED_MD_DIRS:
            problems.append((rel(root, path), None, "Markdown file outside the category folders"))
    return documents


def check_structure(root: Path, category: str, path: Path, problems: list[Problem]) -> None:
    name = rel(root, path)
    if " " in path.name:
        problems.append((name, None, "file names must not contain spaces"))
    try:
        headings = headings_of(read_lines(path))
    except UnicodeDecodeError:
        problems.append((name, None, "file is not valid UTF-8"))
        return

    if not headings or headings[0][0] != 1:
        problems.append((name, headings[0][2] if headings else None,
                         "the document must start with a '#' title"))
    expected_h1 = H1_COUNT.get(category, 1)
    h1 = [h for h in headings if h[0] == 1]
    if len(h1) != expected_h1:
        problems.append((name, h1[1][2] if len(h1) > 1 else None,
                         f"expected {expected_h1} '#' heading(s), found {len(h1)}"))

    h2 = [(title, number) for level, title, number in headings if level == 2]
    titles = [title for title, _ in h2]
    required = REQUIRED[category]

    for section in required:
        if section not in titles:
            problems.append((name, None, f"missing required section '## {section}'"))

    # Required sections that are present must appear in the required order.
    seen, actual = set(), []
    for title, number in h2:
        if title in required and title not in seen:
            seen.add(title)
            actual.append((title, number))
    expected_order = [s for s in required if s in seen]
    for (title, number), want in zip(actual, expected_order):
        if title != want:
            problems.append((name, number,
                             f"section '## {title}' is out of order; '## {want}' must come first"))
            break

    if titles and titles[-1] != "Summary":
        problems.append((name, h2[-1][1], f"'## Summary' must be the last '##' section "
                         f"(the last one is '## {titles[-1]}')"))


# ---------------------------------------------------------------- 2. README contents

def readme_entries(root: Path, problems: list[Problem]) -> set[str] | None:
    readme = root / "README.md"
    if not readme.is_file():
        problems.append(("README.md", None, "README.md is missing"))
        return None
    lines = read_lines(readme)
    start = next((i for i, l in enumerate(lines) if l.strip() == "## Contents"), None)
    if start is None:
        problems.append(("README.md", None, "the '## Contents' section is missing"))
        return None
    block, in_block = [], False
    for number, line in enumerate(lines[start + 1:], start=start + 2):
        if line.startswith("## "):
            break
        if FENCE_RE.match(line):
            if in_block:
                break
            in_block = True
            continue
        if in_block:
            block.append((number, line.rstrip()))
    if not block:
        problems.append(("README.md", lines and start + 1, "no file list found under '## Contents'"))
        return None

    entries, folder = set(), None
    for number, line in block:
        if not line.strip():
            continue
        if not line[0].isspace():
            if not line.endswith("/"):
                problems.append(("README.md", number, f"folder line must end with '/': '{line}'"))
            folder = line.rstrip("/")
        elif line.strip().endswith(".md"):
            if folder is None:
                problems.append(("README.md", number, f"file listed before any folder: '{line.strip()}'"))
            else:
                entries.add(f"{folder}/{line.strip()}")
    return entries


def check_readme(root: Path, documents: list[tuple[str, Path]], problems: list[Problem]) -> int:
    entries = readme_entries(root, problems)
    if entries is None:
        return 0
    actual = {rel(root, path) for _, path in documents}
    for missing in sorted(actual - entries):
        problems.append(("README.md", None, f"document is not listed under '## Contents': {missing}"))
    for extra in sorted(entries - actual):
        problems.append(("README.md", None, f"listed under '## Contents' but does not exist: {extra}"))
    return len(entries)


# ---------------------------------------------------------------- 3. links

def exists_exact_case(root: Path, target: Path) -> bool:
    """True if the path exists with exactly this capitalization (CI runs on a case-sensitive system)."""
    try:
        parts = target.resolve().relative_to(root.resolve()).parts
    except ValueError:
        return target.exists()
    current = root.resolve()
    for part in parts:
        if not current.is_dir() or part not in {p.name for p in current.iterdir()}:
            return False
        current = current / part
    return True


def link_targets(lines: list[str]):
    for number, line in iter_outside_fences(lines):
        text = re.sub(r"`[^`\n]*`", "", line)  # ignore inline code
        for match in INLINE_LINK_RE.finditer(text):
            yield number, match.group(1)
        ref = REF_DEF_RE.match(text)
        if ref:
            yield number, ref.group(1)


def check_links(root: Path, problems: list[Problem]) -> tuple[int, int]:
    files = markdown_files(root)
    checked = 0
    for path in files:
        for number, raw in link_targets(read_lines(path)):
            target = raw.strip("<>").strip()
            if not target or target.startswith(("#", "//")) or SCHEME_RE.match(target):
                continue  # anchors and external links are not checked
            location = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not location:
                continue
            base = root if location.startswith("/") else path.parent
            resolved = base / location.lstrip("/")
            checked += 1
            if not exists_exact_case(root, resolved):
                problems.append((rel(root, path), number, f"broken relative link: {target}"))
    return len(files), checked


# ---------------------------------------------------------------- main

def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (default: the parent of scripts/)")
    root = parser.parse_args().root.resolve()

    problems: list[Problem] = []
    documents = find_documents(root, problems)
    for category, path in documents:
        check_structure(root, category, path, problems)
    listed = check_readme(root, documents, problems)
    files, links = check_links(root, problems)

    for name, line, message in sorted(problems, key=lambda p: (p[0], p[1] or 0, p[2])):
        print(f"{name}:{line}: {message}" if line else f"{name}: {message}")
    print(f"Checked {len(documents)} documents, {listed} README entries, "
          f"{links} relative links in {files} Markdown files.")
    if problems:
        print(f"FAILED: {len(problems)} problem(s) found.")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())