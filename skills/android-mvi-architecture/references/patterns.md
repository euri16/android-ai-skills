# MVI implementation patterns

Use these as options, not mandatory templates.

## Direct ViewModel transition

Suitable for a focused feature with limited state and asynchronous work.

```kotlin
data class FeatureUiState(
    val items: List<ItemUi> = emptyList(),
    val isLoading: Boolean = false,
    val message: String? = null,
)

sealed interface FeatureAction {
    data object Refresh : FeatureAction
    data class ItemSelected(val id: String) : FeatureAction
}
```

The ViewModel receives actions and updates a private mutable state holder. Dependencies own persistence and I/O behavior.

## Pure reducer

Useful when transitions are numerous, need exhaustive tests, or benefit from replay and debugging.

```kotlin
fun reduce(state: FeatureUiState, mutation: Mutation): FeatureUiState =
    when (mutation) {
        Mutation.Loading -> state.copy(isLoading = true, message = null)
        is Mutation.Loaded -> state.copy(items = mutation.items, isLoading = false)
        is Mutation.Failed -> state.copy(isLoading = false, message = mutation.message)
    }
```

Keep side effects outside the pure reducer and feed their results back as mutations.

## Durable state versus effects

Prefer state when the UI must still represent the outcome after recreation, resubscription, or navigation back. Use an effect for a truly transient command such as asking a host to open an external destination.

If an effect is used, define replay, buffering, consumption, and lifecycle behavior. A boolean in durable state is not automatically safer if it can be consumed twice or lost.

## Layer choices

- Call a repository directly from a ViewModel when the feature is small and the repository already exposes the exact operation.
- Add a use case when it represents business policy, composes multiple dependencies, is reused, or improves ownership and testability.
- Add a mapper when translation is non-trivial or shared. Avoid ceremonial one-line classes.
- Split modules when the boundary has independent ownership, reuse, build isolation, or dependency-direction value.

