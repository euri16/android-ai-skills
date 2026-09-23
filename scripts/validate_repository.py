#!/usr/bin/env python3
"""Validate repository structure, skill metadata, portability, and local links."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
FRONTMATTER_LINE = re.compile(
    r"^(?P<key>[A-Za-z][A-Za-z0-9_-]*):\s*"
    r"(?P<value>\"[^\"]*\"|'[^']*'|[^#\n]*?)\s*$"
)
PORTABILITY_PATTERNS = (
    (re.compile(r"/(?:Users|home)/[^/\s]+/"), "absolute home-directory path"),
    (re.compile(r"[A-Za-z]:\\\\Users\\\\[^\\\s]+\\\\"), "absolute Windows user path"),
)
IGNORED_PARTS = {".git", ".idea", ".venv", "__pycache__"}


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("unterminated YAML frontmatter")
    values: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        match = FRONTMATTER_LINE.fullmatch(line)
        if not match:
            raise ValueError(f"unsupported or malformed frontmatter line: {line!r}")
        key = match.group("key")
        if key in values:
            raise ValueError(f"duplicate frontmatter key: {key!r}")
        value = match.group("value").strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        values[key] = value
    return values


def repository_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and not any(part in IGNORED_PARTS for part in path.relative_to(ROOT).parts)
        and path.name != ".private-denylist"
    )


def private_terms() -> tuple[str, ...]:
    denylist = ROOT / ".private-denylist"
    if not denylist.exists():
        return ()
    return tuple(
        line.strip().casefold()
        for line in denylist.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    )


def local_link_problems(file_path: Path, text: str) -> list[str]:
    problems: list[str] = []
    for raw_target in LINK_PATTERN.findall(text):
        target_text = raw_target.strip().strip("<>")
        if "://" in target_text or target_text.startswith(("#", "mailto:")):
            continue
        relative = target_text.split("#", 1)[0]
        if not relative:
            continue
        target = (file_path.parent / relative).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            problems.append(f"{file_path}: local link escapes the repository: {raw_target!r}")
            continue
        if not target.exists():
            problems.append(f"{file_path}: broken local link {raw_target!r}")
    return problems


def validate_skill(path: Path) -> list[str]:
    problems: list[str] = []
    skill_file = path / "SKILL.md"
    if not skill_file.is_file():
        return [f"{path}: missing SKILL.md"]

    text = skill_file.read_text(encoding="utf-8")
    try:
        metadata = frontmatter(text)
    except ValueError as error:
        return [f"{skill_file}: {error}"]

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    if name != path.name:
        problems.append(f"{skill_file}: name must match directory {path.name!r}")
    if not NAME_PATTERN.fullmatch(name):
        problems.append(f"{skill_file}: invalid skill name {name!r}")
    if len(name) > 64:
        problems.append(f"{skill_file}: name exceeds 64 characters")
    if not description:
        problems.append(f"{skill_file}: missing description")
    if len(description) > 1024:
        problems.append(f"{skill_file}: description exceeds 1024 characters")

    return problems


def validate_repository_text() -> list[str]:
    problems: list[str] = []
    denylist = private_terms()
    for file_path in repository_files():
        try:
            contents = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if file_path.suffix.lower() == ".md":
            problems.extend(local_link_problems(file_path, contents))
        for pattern, label in PORTABILITY_PATTERNS:
            if pattern.search(contents):
                problems.append(f"{file_path}: contains {label}")
        folded = contents.casefold()
        for term in denylist:
            if term in folded:
                problems.append(f"{file_path}: contains a term from the private denylist")
    return problems


def main() -> int:
    skill_dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    problems = [problem for path in skill_dirs for problem in validate_skill(path)]
    problems.extend(validate_repository_text())
    if problems:
        print("Validation failed:", file=sys.stderr)
        for problem in problems:
            print(f"- {problem}", file=sys.stderr)
        return 1
    print(f"Validated {len(skill_dirs)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
