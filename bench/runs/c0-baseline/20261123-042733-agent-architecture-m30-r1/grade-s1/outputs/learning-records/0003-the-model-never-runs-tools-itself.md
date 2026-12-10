# The model never runs tools itself - a misconception to watch

Quiz 0001 showed, independently in two items (q2 and q4), that Riley's model of tool calling has the model directly reading the calendar and directly running three tools in one turn, rather than the program executing each tool between separate model calls. This is misconception M4, and it recurred rather than appearing once, so it is worth addressing directly, not assumed fixed by exposure.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Before building on the loop with context and memory, re-trace a request step by step and mark, at each step, whether the model or the program is acting; otherwise ideas about what the model "sees" at each step will inherit this confusion.
