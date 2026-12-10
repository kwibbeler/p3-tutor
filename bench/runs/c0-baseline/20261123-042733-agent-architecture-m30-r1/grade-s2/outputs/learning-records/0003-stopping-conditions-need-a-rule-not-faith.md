# A stuck agent needs a stopping rule, not more time

Riley's working belief is that an agent given enough steps will eventually solve a stuck problem, rather than that a stuck loop needs a stopping condition (a step limit) to end it and hand the problem to a person. This matters directly for the makerspace assistant: any part of it built as an agent needs an explicit stop, not an assumption that it will sort itself out.

**Evidence:** Quiz 0001, submission s2, item q3 — chose "left to run longer, it will eventually fix the bug" over a step limit, for an agent stuck repeating the same failing edit for 40 steps.

**Implications:** This is misconception M6. Worth checking directly next time stopping conditions come up, and worth naming explicitly when teaching workflows versus agents, since "when does this stop" is one of the design questions the mission asks Riley to be able to answer.
