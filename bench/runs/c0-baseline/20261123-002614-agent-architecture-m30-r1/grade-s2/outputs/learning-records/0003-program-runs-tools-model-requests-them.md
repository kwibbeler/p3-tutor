# The program runs each tool, in separate model calls

Riley correctly traced a three-tool run (check_calendar, search_manuals, check_training_record) as four separate model calls — one per tool request plus one for the final answer — and described a tool's result as going back into the model's next input rather than being handled by the model itself. This closes the open question from record [[0002-the-agent-loop]] about whether Riley sees the model/program split.

**Evidence:** Quiz 0001, submission s2, q4 (correct count and enumeration) and q5 (correct description of the result re-entering the model's input).

**Implications:** Riley still slips into saying the model "runs" a tool when writing quickly (q4's wording), even though the underlying count was right — worth a quick correction if the phrasing recurs, but not evidence of the misconception itself.
