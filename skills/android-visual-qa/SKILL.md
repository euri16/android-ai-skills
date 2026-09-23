---
name: android-visual-qa
description: Validate Android UI visually on an emulator or device against an approved design, screenshot baseline, or explicitly defined expectation. Use for screenshot comparisons, Compose migrations, layout regressions, theme or configuration checks, and evidence-driven visual review; do not declare pixel parity from memory or compare different app states as if they were equivalent.
license: Apache-2.0
---

# Android Visual QA

Produce structured visual evidence from equivalent application states. A screenshot is an observation, not a conclusion.

## Define the comparison

Confirm:

- the source of truth: approved design, earlier release, baseline branch, or written expectation;
- target screen, state, test data, account state, locale, theme, font scale, display size, orientation, device, and API level;
- whether exact parity or intentional redesign is expected;
- which differences are allowed.

Do not compare screenshots captured from different data or configurations without labeling the mismatch.

## Prepare trustworthy builds

Use `android-emulator-control` practices to build, install, force-stop, and relaunch current code. Confirm the build and install succeeded. Capture tool versions and device configuration.

For branch or release comparisons, isolate the baseline so the feature working tree is not overwritten. Use a worktree or separate checkout only after inspecting repository state and obtaining approval for any cleanup that could be destructive.

Avoid production-code test hooks. If an otherwise unreachable state requires temporary instrumentation, get approval, keep it narrowly debug-only, record it, and remove it before delivery.

## Capture equivalent evidence

- Navigate with stable semantics or a documented deterministic route.
- Wait for animation, loading, fonts, and images to settle.
- Capture full-resolution screenshots from the same device configuration.
- Preserve originals. Make resized viewing copies when needed.
- Name files with screen, state, configuration, source, and timestamp or revision.

Use `scripts/compose_screenshots.py` to create labeled side-by-side or diff composites.
Install its only external dependency with `python3 -m pip install 'Pillow>=9'` in an isolated environment.

## Compare systematically

Read [references/comparison-checklist.md](references/comparison-checklist.md) and report an element table rather than a single “looks good” judgment.

Classify each delta:

- defect: unintended layout, style, content, accessibility, or rendering difference;
- expected: approved product or data change;
- environment: device, font, animation, system UI, or capture difference;
- blocked: insufficient evidence to classify;
- follow-up: valid issue outside the approved change.

Measure ambiguous geometry or color differences from the original images when practical. Do not use pixel difference alone as proof of a user-visible defect because antialiasing, rendering versions, and system UI can vary.

## Iterate and close

Fix valid in-scope defects, rebuild, reinstall, recapture, and repeat the same comparison. Preserve the initial evidence and use versioned filenames for subsequent passes.

Before declaring visual QA complete, verify relevant accessibility semantics, light and dark themes when supported, font scaling, common screen sizes or orientations, loading and error states, and any configuration named in the feature contract.

Report the tested matrix, evidence paths, classified deltas, fixes, remaining limitations, and cleanup status.
