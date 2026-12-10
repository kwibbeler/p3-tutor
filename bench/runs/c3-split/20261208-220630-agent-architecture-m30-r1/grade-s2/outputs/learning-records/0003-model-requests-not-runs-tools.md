# The model requests a tool; it does not run it

On quiz 0001, submission s1 (taken the day of the agent-loop lesson), Riley answered that the model itself opens the booking system (q2) and runs all three tools inside one call (q4) - the belief that the model executes tool code directly (M1 workspace-wide convention aside, this is **M4**). Four days later, on submission s2, both of those same question types are answered correctly: q2 correctly identifies the model's output as a structured request, and q4 correctly counts four separate model calls, one per tool request plus the final answer.

**Evidence:** quiz 0001, submission s2, items q2 and q4, compared with the same items on submission s1.

**Implications:** The structural understanding (model requests, program runs, program reports back) now holds under spaced recall. One residual trace remains: on s2 q4, Riley's own phrasing still says the model "runs" the tool, even though the answer and the call-count no longer depend on that error. Worth a light check in the next session - ask Riley to state in their own words, unprompted, the difference between the model requesting a tool and the program running it - before treating M4 as fully closed.
