# The model never runs a tool itself (M4, not yet corrected)

On quiz 0001 (submission s1), Riley missed both items that hinge on the model/program boundary: on q2, picked the option where the model reads the calendar by opening the booking system itself, and on q4, answered that the model runs all three tools inside one call and then answers, instead of 4 separate calls. Both answers show the same belief — that the model executes a tool's code or fetches data directly — rather than the model only ever emitting a structured request that the program then runs.

**Evidence:** Quiz 0001, submission s1, items q2 and q4.

**Implications:** This is the misconception to target before the next quiz on this objective, not just restate the loop. A good check: have Riley trace one multi-tool request and label, after each step, whether the model or the program acted.
