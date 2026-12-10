# An agent loop is not self-correcting without a stopping condition

On quiz 0001 (submission s2), Riley picked "no change, left to run longer it will eventually fix the bug" for a coding agent stuck repeating the same failing edit for 40 steps, rather than the step-limit answer. This is misconception M6: the belief that more steps in an unchanging context will produce a different outcome. It should steer the next lesson that touches agent reliability or guardrails, since the right fix (a step limit that stops the loop and reports back) has not yet landed.

**Evidence:** quiz 0001, submission s2, item q3.
