# Repository instructions

This repository contains portable Agent Skills for Android development.

## Requirements

- Keep every skill generic. Do not introduce employer names, private product names, proprietary package IDs, internal endpoints, ticket IDs, branch names, build variants, credentials, or private repository paths.
- Preserve the Agent Skills directory contract: one directory per skill with a required `SKILL.md` whose `name` matches the directory.
- Use progressive disclosure. Keep shared decisions in `SKILL.md`; place conditional detail in focused `references/` files and deterministic helpers in `scripts/`.
- Treat examples as illustrative. Instruct agents to discover the target project's modules, package, variants, build tasks, test stack, and architecture before acting.
- Do not make external changes, commits, pushes, pull requests, destructive device operations, or destructive repository operations without the user's authorization.
- Prefer Android CLI when it is installed and supports the operation. Use SDK tools such as `adb`, `emulator`, and Gradle as explicit fallbacks.

## Validation

Run `python3 scripts/validate_repository.py` after every change. When `skills-ref` is available, also run `skills-ref validate` for every directory under `skills/`.

