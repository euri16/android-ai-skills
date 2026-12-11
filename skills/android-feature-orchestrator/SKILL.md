---
name: android-feature-orchestrator
description: Coordinate an Android feature from intent discovery through implementation, tests, independent review, runtime evidence, guided human validation, and approved delivery. Use when a user asks to build or substantially change an Android feature and wants a complete, collaborative workflow rather than an isolated code edit.
license: Apache-2.0
---

# Android Feature Orchestrator

Own the feature workflow and its evidence. Keep the human involved in product intent, judgment, representative validation, and delivery authorization.

## Operating contract

Maintain a concise feature contract and verification report using the templates in [references/feature-contract.md](references/feature-contract.md) and [references/verification-report.md](references/verification-report.md). Store them in the target repository only when the user authorizes implementation and the repository has an appropriate documentation location. Otherwise keep them in the task response.

### 1. Discover intent

Inspect the repository before asking questions that the code, tests, configuration, or project instructions can answer. Interview the user until these are explicit:

- user or business outcome;
- in-scope and out-of-scope behavior;
- acceptance criteria and important failure paths;
- architectural, compatibility, security, privacy, accessibility, and performance constraints;
- target environments and devices;
- delivery preference: local changes only, commit and push after approval, or PR after approval.

Ask focused questions in small rounds. Do not begin implementation while a high-impact ambiguity could materially change the solution.

### 2. Establish the contract

Write the agreed feature contract. Connect every acceptance criterion to planned evidence: unit test, integration test, UI test, static check, build, journey (written with `android-qa-journeys`), emulator or device observation, or guided human test.

State assumptions and exclusions. Get explicit confirmation when the contract contains a product choice the repository cannot resolve.

### 3. Implement with tests

- Follow repository instructions and existing architecture before loading or applying architecture-specific skills.
- Make the smallest coherent change that satisfies the contract.
- Treat tests as part of implementation, not a later cleanup phase.
- Record versions and commands that affect reproducibility.
- Keep credentials, user data, production data, and private configuration out of code, fixtures, screenshots, and logs.

Use `android-mvi-architecture` only when the project uses MVI or the user has selected it. Use `android-unit-testing` for local test design. Use `android-qa-journeys` to turn acceptance criteria into journeys, and `android-emulator-control` and `android-visual-qa` for runtime validation when those capabilities are needed and available.

### 4. Review independently

Request a reviewer with fresh context when independent review is available. Give the reviewer the feature contract, the diff, relevant repository instructions, and executed test evidence. Do not give it a predetermined conclusion.

Triage every finding:

- valid: explain impact and fix it;
- invalid: record a short technical rationale;
- deferred: use only when outside the approved scope, and make the remaining risk visible.

Rerun affected checks after each repair. Repeat review when the fix materially changes the design or risk.

### 5. Verify on Android

Prefer Android CLI for supported build, install, emulator, layout, screen, and input operations, and run journeys through the official `android-cli` skill or Android Studio. Discover its actual command surface and version first. Use Gradle and Android SDK tools as fallbacks when required.

Verify the installed artifact was produced from the current code. Force-stop and relaunch instead of assuming an install restarted the process. Exercise the primary flow, persistence or restoration behavior, failure paths, accessibility semantics, relevant configurations, logs, and layout. Preserve reproducible commands and evidence paths.

Machine verification should be exhaustive relative to the contract. Do not transfer the full regression burden to the user.

### 6. Guide human validation

Propose three to five short tests that let the user experience the important behavior and inspect the highest-risk outcomes. Include setup, action, and expected result. These tests are representative acceptance checks, not a repetition of every automated or agent-run test.

Present the change summary, evidence, remaining limitations, and code areas worth reviewing. Wait for explicit approval.

### 7. Deliver only after approval

Do not commit feature work before the approval gate unless the user explicitly selected a different policy during discovery. Do not push, create a PR, publish artifacts, or mutate remote state without authorization for that action.

After approval, perform only the chosen delivery action. Report the commit, branch, push, or PR result and any checks still running.

## Stop conditions

Stop and ask for direction when acceptance criteria conflict, a destructive device or repository action is required, credentials or unavailable external systems block meaningful verification, or the next action needs authority not already granted.

Do not claim completion when required evidence is missing. Mark the feature as blocked or partially verified and name the exact gap.

