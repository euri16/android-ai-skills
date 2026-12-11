---
name: android-qa-journeys
description: Turn acceptance criteria or a user story into manual QA test cases written as Android Journeys (`.journey.xml`), the official format that the Android CLI `android-cli` skill and Android Studio execute on a device, then triage the run. Use when an agent must write, review, or fix journeys, plan manual or exploratory QA for an Android feature, trace acceptance criteria to runtime checks, or decide whether a failed journey is a real bug, a journey defect, or an agent error; not for Compose UI, Espresso, or unit test code.
license: Apache-2.0
---

# Android QA Journeys

Write journeys whose expected results come from the acceptance criteria, not from the implementation. Executing a journey is already solved by official tooling; the weak spot is the oracle. The official evaluator treats the journey as the source of truth, so a wrong expectation produces a wrong verdict with a screenshot attached.

## Gather the oracle

Start from acceptance criteria, a user story, a design, or another written statement of intended behavior. Number every criterion (`AC-1`, `AC-2`, ...) so each journey can cite them.

- Never take an expected result from the source code, existing tests, or the current app behavior. Code that contains a bug leads a model to write expectations that confirm the bug.
- Learn navigation and visible labels from the running app (inspect it with `android layout` or screenshots, without changing data), from string resources, or from designs. Read code only for that. If none of these is available, write the labels you expect, mark each one as unconfirmed in the open questions, and expect some journey defects on the first run.
- When a criterion is ambiguous, incomplete, or silent about a value the journey needs, do not fill the gap from the implementation. Ask the user. If they are unavailable or tell you to proceed, state the assumption in the journey's `<description>` and in the open questions.
- If no written criteria exist, draft them from the user's description of the feature and get them confirmed before writing journeys.

## Design the cases

For every criterion, plan at least one journey that would fail if the criterion were violated. Then add the cases a careful tester adds without being told. Read [references/journey-writing.md](references/journey-writing.md) for the heuristics and the step-writing rules.

Deliver, together with the journeys, a traceability table (criterion, journey file, and the exact verification action that checks it) and the list of open questions and assumptions. Put them in the reply, or in a file when the user names one. A criterion without a verification action is not covered, whatever the number of journeys.

## Write the journeys

Use the official format: one `<journey name="...">` per file, with a `<description>` and an ordered `<actions>` list. Store files as `src/journeysTest/<kebab-name>.journey.xml` in the app module unless the project already uses another location.

- The description names the criteria covered, the starting state the journey needs (for example "starts with no lists"), and any assumption.
- The app is already in the foreground when a journey starts. Do not add a launch step.
- Create the data each journey checks inside the journey. Journeys must not depend on each other. When an exact value depends on the absence of other data, declare that starting state instead of trying to build it with steps.
- One interaction per action, with its location and the visible result that shows it worked.
- Verification actions start with "Verify" (the evaluator also accepts "Check") and describe only the current screen. Put every expectation that matters in its own verification; the result described in an interaction step only tells the evaluator when the step is done.
- State expected values exactly, as the criteria define them.
- Keep journeys short, about 20 actions at most. Split long ones by criterion.

Run `python3 scripts/lint_journeys.py <file-or-directory>` and fix every error before review. Read each warning and fix it or keep it on purpose.

## Review adversarially

Before the run, have a second agent, preferably from another model provider, review the journeys against the criteria without seeing the implementation. After the run, have it review the report. Use the prompts and output format in [references/adversarial-review.md](references/adversarial-review.md). If no second agent is available, use a fresh session of the same agent that sees only the review inputs, or ask the user to review, and say which reviewer was used.

## Run

Make sure the device runs the current code: a successful build and install of the target variant, then a fresh launch. Use `android-emulator-control` practices when available. Record the device, API level, locale, time zone, and the build or commit.

Prepare each journey's declared starting state. Clearing app data or reinstalling deletes data: ask the user first unless that exact action was already authorized, and use a test device or emulator.

Execute each journey by following the official Android CLI `android-cli` skill, section "Running journey tests", or from Android Studio. Do not rewrite or soften a journey during the run. A journey that cannot be executed as written is a journey defect to fix afterwards, not something to work around.

## Triage

Classify every failed or doubtful step:

- **app defect**: the app violates a criterion, and the evidence shows it;
- **journey defect**: the step is ambiguous, impossible, uses a wrong label, or expects something the criteria do not say;
- **agent error**: the evaluator misread the screen, miscounted, or acted on the wrong element;
- **environment**: device, data, starting state, network, or configuration problem;
- **blocked**: not enough evidence to decide.

Confirm each app defect before reporting it: reproduce it, or check the layout dump and screenshot of the failing step. Report the criterion, the journey action, the expected and actual results, the evidence, and the classification. Report passes that rest on weak evidence too: a passed verification that involves counting or reading a value deserves the same scrutiny as a failure.
