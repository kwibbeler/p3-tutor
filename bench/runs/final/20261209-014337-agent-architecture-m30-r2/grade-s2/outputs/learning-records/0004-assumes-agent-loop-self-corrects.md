---
status: active
---

# Assumes a stuck agent loop will fix itself given enough steps (M6)

On a question about a coding agent repeating the same failing edit for 40 steps, Riley chose "no change needed, it will eventually fix the bug" over adding a step limit.
The loop's inputs (the same failing test) are not changing, so there is no reason for the model's output to change either; a stopping condition is what turns a stuck loop into a reported failure instead of a silent, indefinite one.

**Evidence:** quiz 0001, submission s2, item q3 (graded `wrong`, misconception `M6`, in `grades/0001-s2.json`).

**Implications:** This matters directly for the makerspace assistant's design review: Riley's mission includes arguing for budget control, and an agent with no stopping condition is a cost and reliability risk. Worth revisiting with a concrete runaway-cost framing (steps or tokens spent for no progress) rather than only a correctness framing.
