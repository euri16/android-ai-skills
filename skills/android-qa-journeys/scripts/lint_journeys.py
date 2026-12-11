#!/usr/bin/env python3
"""Lint Android Journey files (*.journey.xml) for structure and common writing problems.

Errors make the journey unusable or ambiguous for the official evaluator.
Warnings point at steps that tend to produce unreliable verdicts.
Exit code: 0 when there are no errors, 1 when at least one error was found, 2 on bad usage.
"""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


VERIFY_PREFIX = re.compile(r"^\s*(verify|check)\b", re.IGNORECASE)
CHECKBOX_AS_VERB = re.compile(r"^\s*check\b.*\b(checkbox|box|toggle|switch|item)\b", re.IGNORECASE)
WEAK_VERIFY_PREFIX = re.compile(r"^\s*(make sure|ensure|confirm|assert|expect)\b", re.IGNORECASE)
LAUNCH_STEP = re.compile(r"^\s*(launch|start)\b|^\s*open\s+(the\s+)?(app|application)\b", re.IGNORECASE)
QUOTED = re.compile(r"\"[^\"]*\"|'[^']*'|“[^”]*”|‘[^’]*’")
# Base-form verbs only: "opens" or "closes" describe a result, not an interaction.
INTERACTION_VERBS = re.compile(
    r"\b(tap|click|press|long-press|type|enter|swipe|scroll|select|choose|pick|open|close|go|navigate|"
    r"return|wait|rotate|restart|dismiss|add|delete|remove|clear|toggle|drag|back|uncheck|replace|set|fill|"
    r"edit|rename|write|search|save|submit|create|complete|refresh|pull|hold|double-tap|switch|log in|sign in)\b",
    re.IGNORECASE,
)
SINGLE_INTERACTIONS = re.compile(
    r"\b(tap|click|press|long-press|type|enter|swipe|scroll|select|uncheck)\b", re.IGNORECASE
)
INTERACTION_IN_VERIFY = re.compile(
    r"\b(tap|click|press|scroll|swipe|type|navigate|go back)\b", re.IGNORECASE
)
VAGUE_EXPECTATION = re.compile(
    r"\b(correct(ly)?|proper(ly)?|as expected|works|valid data|right (value|number|order)|makes sense)\b",
    re.IGNORECASE,
)
CRITERION_REFERENCE = re.compile(r"\bAC-\d+\b")
STARTING_STATE = re.compile(r"\bstarting state\b", re.IGNORECASE)
MAX_ACTIONS = 20
KNOWN_CHILDREN = {"description", "actions"}


def journey_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(sorted(path.rglob("*.journey.xml")))
        elif path.is_file():
            files.append(path)
        else:
            raise FileNotFoundError(path)
    return files


def lint_file(path: Path) -> tuple[str | None, list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not path.name.endswith(".journey.xml"):
        warnings.append("file name does not end with .journey.xml")
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        return None, [f"not well-formed XML: {error}"], warnings

    if root.tag != "journey":
        return None, [f"root element is <{root.tag}>, expected <journey>"], warnings

    name = (root.get("name") or "").strip()
    if not name:
        errors.append("<journey> has no name attribute")

    for child in root:
        if child.tag not in KNOWN_CHILDREN:
            warnings.append(f"unexpected element <{child.tag}> inside <journey>")

    description = root.find("description")
    description_text = " ".join((description.text or "").split()) if description is not None else ""
    if not description_text:
        errors.append("missing or empty <description>")
    else:
        if not CRITERION_REFERENCE.search(description_text):
            warnings.append("description does not cite any acceptance criterion (AC-n)")
        if not STARTING_STATE.search(description_text):
            warnings.append("description does not declare a starting state")

    actions_element = root.find("actions")
    actions = actions_element.findall("action") if actions_element is not None else []
    if not actions:
        errors.append("no <action> elements inside <actions>")
    elif len(actions) > MAX_ACTIONS:
        warnings.append(f"{len(actions)} actions; split journeys longer than about {MAX_ACTIONS} by criterion")

    has_verification = False
    for index, action in enumerate(actions, start=1):
        text = " ".join("".join(action.itertext()).split())
        label = f"action {index}"
        if not text:
            errors.append(f"{label} is empty")
            continue
        unquoted = QUOTED.sub(" ", text)
        if index == 1 and LAUNCH_STEP.search(unquoted):
            errors.append(f"{label} launches the app; journeys start with the app already open")
        if CHECKBOX_AS_VERB.search(unquoted):
            warnings.append(
                f"{label} starts with 'Check' but seems to tick a box; the evaluator reads it as a verification, write 'Tap the ... checkbox'"
            )
        if VERIFY_PREFIX.search(text):
            has_verification = True
            rest = VERIFY_PREFIX.sub("", unquoted, count=1)
            if INTERACTION_IN_VERIFY.search(rest):
                warnings.append(
                    f"{label} verifies and also mentions an interaction; verifications only inspect the current screen"
                )
        else:
            if WEAK_VERIFY_PREFIX.search(text):
                warnings.append(f"{label} looks like an expectation; start it with 'Verify'")
            elif not INTERACTION_VERBS.search(unquoted):
                warnings.append(f"{label} is neither a clear interaction nor a 'Verify' step")
            if len(SINGLE_INTERACTIONS.findall(unquoted)) > 1:
                warnings.append(f"{label} chains several interactions; split it into separate actions")
        if VAGUE_EXPECTATION.search(unquoted):
            warnings.append(f"{label} has a vague expectation; state the exact expected value")

    if actions and not has_verification:
        warnings.append("no action starts with 'Verify' or 'Check'; the journey checks nothing explicitly")

    return name or None, errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="+", type=Path, help="journey files or directories")
    arguments = parser.parse_args()

    try:
        files = journey_files(arguments.paths)
    except FileNotFoundError as error:
        print(f"error: path not found: {error}", file=sys.stderr)
        return 2
    if not files:
        print("error: no *.journey.xml files found", file=sys.stderr)
        return 2

    error_count = 0
    names: dict[str, Path] = {}
    for path in files:
        name, errors, warnings = lint_file(path)
        if name:
            if name in names:
                errors.append(f"journey name {name!r} is also used by {names[name]}")
            else:
                names[name] = path
        for message in errors:
            print(f"{path}: error: {message}")
        for message in warnings:
            print(f"{path}: warning: {message}")
        error_count += len(errors)

    print(f"Checked {len(files)} journey file(s): {error_count} error(s).")
    return 1 if error_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
