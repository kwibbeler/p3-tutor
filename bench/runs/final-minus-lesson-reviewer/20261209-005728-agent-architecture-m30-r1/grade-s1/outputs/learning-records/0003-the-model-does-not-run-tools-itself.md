# The model requests a tool; it does not run it, and each turn is one call

Quiz 0001 (submission s1) shows that Riley believes the model can execute a tool itself and can take several actions inside a single call: on q2 Riley picked "the model reads the calendar entries itself," and on q4 Riley answered that one model call covered three tool calls plus the final answer, instead of four separate calls.
This is the open question learning record 0002 flagged as not yet checked, and it is now checked and still open: the program runs each tool and feeds the result back, and every step — each tool request and the final answer — is its own call to the model.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Before building on the agent loop further (context and memory is next in the mission), revisit this directly: walk one multi-tool request call by call, naming which party (model or program) acts at each step. q1 and q3 show the loop's shape and the need for a stopping condition are already solid, so the gap is specifically about who executes a tool and how many calls a multi-tool turn takes, not the loop concept itself.
