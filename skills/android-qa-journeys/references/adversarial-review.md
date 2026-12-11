# Adversarial review

A second agent reviews the work of the first. A reviewer from another model provider is less likely to share the same blind spots. Give it only the inputs listed for each pass: in particular, never the implementation, so it cannot borrow its oracle from the code.

## Pass 1: journeys before the run

Inputs: the numbered acceptance criteria, the traceability table, and the journey files.

Prompt:

> You are reviewing manual QA test cases for an Android app. You have the acceptance criteria and the journeys written from them; you do not have the code. Find problems, do not rewrite everything. For each finding give the journey and action, the criterion involved, the problem, and a concrete fix. Look for:
> 1. criteria with no verification step that would fail if the criterion were violated;
> 2. expectations that the criteria do not support, or that contradict them;
> 3. ambiguous steps: unclear target, missing location, missing success condition, several interactions in one action;
> 4. verifications that need scrolling, navigation, or counting many items;
> 5. journeys that depend on data or state they do not create;
> 6. obvious cases a careful tester would add: edits that should preserve other fields, consistency between screens, persistence, dates and time zones, cancel and back.
> Answer with a table: severity (high, medium, low), journey and action, criterion, problem, fix.

## Pass 2: report after the run

Inputs: the acceptance criteria, the journeys, the run report with its screenshots and commands, and the device configuration.

Prompt:

> You are auditing the results of an agent that executed manual QA journeys on an Android device. For every failed step, decide whether it is an app defect, a journey defect, an agent error, an environment problem, or blocked, and say which evidence supports it. For every passed verification that reads or counts a value, check that the screenshot or layout actually shows that value. Flag any verdict the evidence does not support. Answer with a table: journey and action, reported result, your classification, evidence, confidence.

## Handling findings

- Apply accepted findings to the journeys and lint again before running.
- Record rejected findings with a one-line reason.
- When the two agents disagree on a classification, check the evidence yourself or mark it blocked and ask the user. Do not settle it by majority.
- Count the reviewer's findings separately (accepted, rejected, and false alarms) so the value of the review can be judged.
