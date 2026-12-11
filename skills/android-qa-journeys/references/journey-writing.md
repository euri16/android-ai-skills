# Writing journeys

## Format

```xml
<journey name="Rename a saved note">
  <description>
    Covers AC-3 and AC-4. Renaming a note keeps its other fields.
    Starting state: any. Assumption: new notes are not pinned (open question 2).
  </description>
  <actions>
    <action>Tap the "New note" button at the bottom of the list screen. The editor opens with an empty title field.</action>
    <action>Type "Groceries" in the title field at the top of the editor</action>
    <action>Tap "Save". The editor closes and the list screen shows a note titled "Groceries".</action>
    <action>Verify that the note "Groceries" shows the label "Pinned: no"</action>
  </actions>
</journey>
```

The official evaluator reads each `<action>` as either an interaction or, when it begins with "Verify" or "Check", an expectation about the current screen. An action that is neither is reported as a malformed journey. Because of that prefix rule, never start an interaction with "Check": write "Tap the 'Eggs' checkbox", not "Check 'Eggs'".

## Step rules

- **Precise target.** Name the element by its visible text or accessibility label and say where it is: "Tap 'Save' in the top bar", not "save it".
- **Success condition in the step.** Say what the screen shows once the interaction is done, so the evaluator knows when to move on.
- **One interaction per action.** The evaluator splits compound actions, but discrete steps are more reproducible.
- **Verify the current screen only.** A verification does not scroll or navigate. If the value is off screen, add a scroll action first.
- **Exact expected values.** Write the value the criterion defines ("shows 2 pending tasks"), never "shows the correct count".
- **No hidden knowledge.** Do not reference resource IDs, internal names, or code paths the evaluator cannot see on screen.
- **No launch step.** The app is already open. Start from the first screen the user sees.
- **Dates and pickers.** Enter dates through the picker's text input mode when it has one, in the format the screen shows, and verify the date as displayed. Record the locale the format assumes.
- **Interaction results are not checks.** The visible result written after an interaction ("The editor closes") helps the evaluator know the step is done; if it does not happen, the step fails as an unexpected behavior, but the report will not name it as an expectation. Anything a criterion requires goes in its own "Verify" action.

## Counting and reading values

Counting is a documented weak spot of agent evaluators. Design around it:

- Create a small, known amount of data inside the journey (two or three items), so the expected number is obvious.
- Verify a number the app displays ("the Pending card shows 2") rather than asking the evaluator to count list items.
- When a number must match a list, keep the list short enough to fit on one screen and state both sides: "the list shows exactly two tasks, 'A' and 'B', and the Pending card shows 2".
- Put one value per verification when the values could be confused.

## Case heuristics

Beyond one positive case per criterion, consider:

- **Negative and invalid input**: empty, too long, duplicate, and disallowed values when the criteria define them.
- **Boundaries**: limits, zero, one, and many; first and last items.
- **State transitions**: every way an item can change state, and back.
- **Edit preserves what was not edited**: after editing one field, verify the other fields and any derived data (counters, history, timestamps) the criteria describe.
- **Persistence**: leave the screen or restart the app, then verify the data survived.
- **Cross-screen consistency**: the same fact shown in two places (a list and a summary, a detail and a badge) agrees.
- **Dates, times, and locale**: values shown and pre-filled in pickers match the stored value; run date-related journeys on a device whose time zone is not UTC, and record the zone.
- **Undo, cancel, and back**: leaving a flow without saving changes nothing.
- **Configuration**: rotation, dark theme, and large font only when the criteria or the risk justify it.

Pick by risk. A handful of journeys that each check a criterion precisely beats many journeys that only walk through screens.

These heuristics come from established exploratory testing practice:

- Edit, persistence, and state heuristics: CRUD and "Follow the Data" in the [Test Heuristics Cheat Sheet](https://www.ministryoftesting.com/articles/test-heuristics-cheat-sheet) by Elisabeth Hendrickson, James Lyndsay, and Dale Emery.
- Cross-screen consistency: the "Product" consistency oracle (each element consistent with comparable elements in the same product) in Michael Bolton and James Bach's [FEW HICCUPPS](https://developsense.com/blog/2012/07/few-hiccupps).
- Dates and time zones: "Crossing Time Zones" in the same cheat sheet, and the time zone anti-patterns in Philip Koopman's [Date and Time](https://users.ece.cmu.edu/~koopman/lectures/ece642/19_DateTime.pdf) lecture.

## Open questions

List every gap the criteria leave: undefined messages, limits, ordering, rounding, empty states, and time zone rules. Ask the user instead of inferring the answer from code.
