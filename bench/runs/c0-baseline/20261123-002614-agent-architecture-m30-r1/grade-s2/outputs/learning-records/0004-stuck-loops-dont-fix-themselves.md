# Misconception to work on: a stuck agent loop will eventually fix itself

On a scenario where a coding agent repeats the same failing edit for 40 steps with all of them still in context, Riley chose "no change — left to run longer, it will eventually fix the bug" over a step limit. This is misconception M6: believing an agent doesn't need an explicit stopping condition because it will converge given enough time. It matters directly for the makerspace assistant, where an open-ended tool loop (e.g. retrying a failed booking) needs a designed stop, not faith that it resolves itself.

**Evidence:** Quiz 0001, submission s2, q3.

**Implications:** Revisit this with a lesson or worked example on stopping conditions (step limits, repeated-state detection) before Riley designs the assistant's loop for the design review.
