# Test matrix prompts

## State holder or ViewModel

- Initial state and initialization work.
- Each user input and resulting state transition.
- Loading, success, empty, and failure outcomes.
- Cancellation, replacement of in-flight work, and duplicate input if relevant.
- Durable state restoration or persistence requirements.
- One-time effect delivery and replay policy.

## Reducer

- Every mutation or result type.
- State fields that must be preserved.
- Idempotent or repeated inputs.
- Invalid combinations that should be impossible.

## Use case or domain operation

- Business rule branches and boundary values.
- Dependency success and failure.
- Ordering or composition of multiple dependencies.
- Cancellation and dispatcher behavior when part of the contract.

## Repository

- Mapping between storage, network, and domain values.
- Cache, stale data, retry, and source-of-truth policy.
- Read and write failures.
- Persistence and migration behavior.
- Concurrency and atomicity where material.

## Mapper or formatter

- Representative values.
- Null, empty, unknown, and boundary inputs.
- Localization or timezone behavior when relevant.
- Lossy conversions and fallback values.

## Regression

First reproduce the defect with a failing test at the lowest trustworthy level. Then fix the production behavior and prove the test passes. Add a higher-level test only when it protects a different integration risk.

