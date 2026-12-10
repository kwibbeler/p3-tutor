# Riley believes the model executes tools itself (M4)

Quiz 0001, submission s1 showed the same misconception twice, independently: Riley picked the option where the model reads the calendar directly (q2), and separately answered "1" because the model "runs the 3 tools itself" in one call (q4). This is M4: the model only ever outputs a text request naming a tool and its arguments; the program is what actually runs the tool and feeds the result back. Two independent wrong answers converging on the same belief is stronger evidence than either alone, so the model/program split needs direct re-teaching before building on tool calling further.

**Evidence:** quiz 0001, submission s1, items q2 and q4.

**Implications:** Don't move on to multi-step tool chains or parallel tool calls until this is corrected — they'll compound the same confusion. A good check: have Riley narrate a multi-tool run step by step, labeling each step "model" or "program."
