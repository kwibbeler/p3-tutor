# The stopping condition is not yet solid

On quiz 0001, submission s2 (taken four days after the agent-loop lesson, from memory), Riley picked "let it run longer, it will eventually fix the bug" for a coding agent stuck repeating the same failing edit for 40 steps, rather than a step limit. That is M6: believing an agent loop will succeed given enough time, rather than needing an explicit safeguard to stop it. This matters directly for the makerspace assistant and for the design review, since any tool-calling loop (booking, manual search) needs a stated stopping condition, not just a correct happy path.

**Evidence:** quiz 0001, submission s2, item q3.

**Implications:** The next lesson on agent design should cover stopping conditions explicitly (step limits, loop detection, handing off to a person) before Riley argues for an architecture at the design review.
