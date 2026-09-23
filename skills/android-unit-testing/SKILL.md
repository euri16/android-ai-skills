---
name: android-unit-testing
description: Write, repair, or review local Android and Kotlin unit tests using the target repository's existing frameworks and conventions. Use for ViewModels, reducers, use cases, repositories, mappers, coroutine logic, and other JVM-testable behavior; use instrumentation or UI testing when behavior depends on the Android runtime or rendering.
license: Apache-2.0
---

# Android Unit Testing

Produce focused tests that protect observable behavior and remain useful during refactoring.

## Discover the test environment

Before editing, inspect:

- the source under test and its callers;
- nearby tests and shared fixtures;
- Gradle test dependencies and tasks;
- coroutine dispatcher or scheduler rules;
- mocking, assertion, Flow-testing, and parameterization libraries;
- generated code, Android framework dependencies, and Robolectric usage.

Follow sound local conventions. Do not add MockK, Mockito, Turbine, Truth, Robolectric, or another library when the project already has an adequate approach.

## Choose the correct test level

- Local unit test: pure Kotlin, state transitions, orchestration, mapping, validation, and repository behavior behind fakes.
- Robolectric test: Android framework behavior that can be meaningfully represented on the JVM.
- Instrumented or Compose UI test: platform integration, accessibility semantics, rendering, navigation, and behavior requiring a device.
- Journey or guided runtime check: high-level user flow evidence. Do not use it as the only proof of deterministic business logic.

When a local test would mock most of the Android runtime, move the behavior to a more testable boundary or select the correct higher-level test.

## Design the test matrix

Derive cases from the feature contract and control flow. Cover the primary outcome, material failure paths, boundary values, cancellation or concurrency behavior when relevant, and regressions being fixed. Avoid duplicating the same behavior across several tests without a reason.

Read [references/test-matrix.md](references/test-matrix.md) for component-specific prompts.

## Write maintainable tests

- Name the observable behavior and condition.
- Use arrange, act, assert structure without excessive comments.
- Prefer small fakes or real value objects when mocks would expose implementation details.
- Control time and coroutine scheduling deterministically.
- Assert state and outputs before verifying incidental calls.
- Keep fixtures minimal and make the important input visible in the test.
- Do not weaken production visibility, add test-only production branches, or sleep to fix timing.

## Execute and diagnose

Run the narrowest relevant Gradle task first, then the broader module or project checks required by repository instructions. Confirm the test actually ran. If a test fails, distinguish production defect, invalid expectation, race, environment problem, and flaky dependency before changing code.

Report commands, counts when available, results, and anything not executed. Never claim coverage from the number of tests alone.

