---
name: android-mvi-architecture
description: Design, implement, or review an Android feature that uses Model-View-Intent or another unidirectional state architecture. Use when the target project already uses MVI, the user chooses MVI, or the task explicitly concerns immutable UI state, intents, reducers, effects, and layer boundaries; do not impose MVI on unrelated projects.
license: Apache-2.0
---

# Android MVI Architecture

Help the project express predictable state transitions without turning one team's conventions into universal Android rules.

## Start with repository evidence

Read project instructions, nearby features, module boundaries, dependency injection, navigation, coroutine patterns, and tests before proposing a shape. Identify which MVI vocabulary the project already uses, such as action, intent, event, mutation, result, state, or effect.

If the project does not use MVI and the user did not request it, explain the tradeoff before introducing it. Prefer consistency with a sound existing architecture over a parallel framework.

## Model the feature

Define:

- an immutable UI state that contains renderable information;
- user or system inputs with precise names;
- deterministic state transitions where practical;
- asynchronous work at an explicit boundary;
- one-time outcomes only when they cannot be represented safely as durable state;
- ownership of validation, persistence, and error mapping.

Keep Android framework types out of domain logic when doing so improves testability. Avoid state fields that duplicate each other or can become contradictory.

## Choose boundaries proportionally

A small feature may need only a screen, state holder or ViewModel, and repository. Add use cases, mappers, separate API modules, or reducer abstractions only when they isolate meaningful business policy, reuse, ownership, or testing concerns.

Do not prescribe Hilt, a module taxonomy, dispatcher wrapper, reducer library, or navigation framework unless the project already uses it or the user chooses it.

For common implementation shapes and their tradeoffs, read [references/patterns.md](references/patterns.md).

## Coroutines and state

- Prefer structured concurrency and lifecycle-aware collection.
- Keep blocking disk, network, and CPU-heavy work off the main thread.
- Make cancellation behavior intentional.
- Expose read-only state to UI consumers.
- Use `StateFlow`, Compose state, or the project's established observable type consistently.
- Choose collection, `combine`, `flatMapLatest`, or explicit refresh based on data ownership and behavior. No single operator is universally correct.

## Compose boundary

Keep screen content testable by passing state and callbacks. Hoist state to the appropriate owner. Put UI-only derivations near the UI when cheap and stable; put business rules, persistence decisions, and cross-screen policy outside composables.

Provide meaningful accessibility semantics and stable keys where lists or dynamic content require them.

## Review checklist

- Every input has an intentional state transition or effect.
- Loading, empty, content, and failure behavior cannot contradict each other.
- Process recreation and persistence requirements are explicit.
- One-time effects cannot replay unexpectedly after lifecycle changes.
- Coroutine ownership, cancellation, and dispatching are testable.
- UI code does not own business or persistence policy.
- Module and dependency directions match the repository.
- Tests cover transitions and the failure modes named in the feature contract.

Report which decisions came from the repository, which were user choices, and which are recommendations.

