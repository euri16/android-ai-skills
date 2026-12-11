# Android AI Skills

Portable Agent Skills for building and verifying Android software with an AI coding agent.

The collection focuses on the work that happens after a prompt: clarifying intent, implementing a feature, testing it, reviewing it independently, validating it on an emulator or device, and preserving human authority over delivery.

## Skills

| Skill | Use it for |
| --- | --- |
| [`android-feature-orchestrator`](skills/android-feature-orchestrator/SKILL.md) | Coordinate a feature from interview through evidence and human approval |
| [`android-mvi-architecture`](skills/android-mvi-architecture/SKILL.md) | Design or review an Android feature that uses unidirectional state and MVI |
| [`android-unit-testing`](skills/android-unit-testing/SKILL.md) | Add or repair focused local tests using the project's existing test stack |
| [`android-emulator-control`](skills/android-emulator-control/SKILL.md) | Build, install, drive, and inspect an Android app on an emulator or device |
| [`android-visual-qa`](skills/android-visual-qa/SKILL.md) | Compare rendered Android UI against a baseline or approved design |
| [`android-qa-journeys`](skills/android-qa-journeys/SKILL.md) | Write manual QA journeys from acceptance criteria and triage their runs |

Each skill follows the [Agent Skills specification](https://agentskills.io/specification). The files are intentionally client-neutral. Product-specific metadata under `agents/` is optional and does not replace the portable `SKILL.md` entry point.

## Install

Clone the repository, then copy or symlink the skills you want into the skills directory supported by your agent client.

Example for Codex:

```bash
git clone https://github.com/euri16/android-ai-skills.git
mkdir -p ~/.codex/skills
ln -s "$PWD/android-ai-skills/skills/android-feature-orchestrator" ~/.codex/skills/android-feature-orchestrator
```

Example for Claude Code:

```bash
mkdir -p ~/.claude/skills
ln -s "$PWD/android-ai-skills/skills/android-feature-orchestrator" ~/.claude/skills/android-feature-orchestrator
```

Repeat for any additional skill. Restart or refresh the client if it caches skill discovery.

Android CLI currently installs skills from its own official catalogue through `android skills add`. These personal skills are installed through the compatible client skill directory, not through that catalogue command.

## Validate

The validation scripts support Python 3.10 or newer. The optional visual comparison helper also requires Pillow 9 or newer, installed in an isolated environment.

Run the repository checks:

```bash
python3 scripts/validate_repository.py
```

For spec-level validation, install the Agent Skills reference implementation and validate each skill directory:

```bash
for skill in skills/*; do
  skills-ref validate "$skill"
done
```

The reference validator is provided as a reference implementation by the Agent Skills project. Review third-party skills and scripts before allowing an agent to execute them.

## Design principles

- Preserve the user's intent and authorization boundaries.
- Inspect the repository before imposing an architectural or testing convention.
- Prefer observable evidence over claims that a task is complete.
- Keep exhaustive machine verification separate from concise human validation.
- Never commit, push, create a PR, or mutate a remote system without the required approval.
- Keep examples generic and free of employer, client, product, or private-project details.

## Provenance

These skills are authored and maintained by Eury Pérez. They were generalized from Eury's personal working methods and private skill experiments. No employer-specific source code, credentials, product identifiers, or internal workflows are included.

## License

Licensed under the Apache License 2.0. See [LICENSE](LICENSE).
