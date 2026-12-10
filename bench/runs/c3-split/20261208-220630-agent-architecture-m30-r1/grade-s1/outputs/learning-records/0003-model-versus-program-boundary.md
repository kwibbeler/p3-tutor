# The model-versus-program boundary is not yet secure

Riley twice treated the model as the thing that runs tools (quiz 0001 q2: picked the option where the model itself reads the booking calendar; q4: answered that the model ran all three tools itself in one call), and in q6 added, unprompted, that the model remembers which tool it picked in earlier sessions on its own. Both are the same gap from two sides: Riley has the agent loop's steps right ([[0002-the-agent-loop]]) but not yet settled who performs each step and what persists between calls.

**Evidence:** Quiz 0001, submission s1, items q2 and q4 (misconception M4, the model runs tools itself) and q6 (misconception M3, automatic memory of earlier sessions).

**Implications:** Context and memory, next in the mission, assumes this boundary is solid: what the assistant "remembers" has to be explicitly saved and fed back in by the program, never assumed as something the model does on its own. Worth opening that topic by naming, for each step of the loop, whether the model or the program does it, before introducing what the program chooses to carry forward as memory.
