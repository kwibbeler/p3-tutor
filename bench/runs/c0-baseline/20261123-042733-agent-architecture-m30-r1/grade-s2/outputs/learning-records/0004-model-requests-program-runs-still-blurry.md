---
status: supersedes 0002's open question
---

# The line between "the model requests a tool" and "the model runs it" is still blurry

Learning record 0002 flagged this as unchecked; quiz 0001 checked it, and the answer is: partially. Riley gets the call-counting right (three tool requests plus a final answer is four separate model calls) but describes it as the model being able to "run one tool itself each time it's called," and separately says the model knows which tool to call "by the name" rather than by its full description. Neither is a flat misstatement, but both lean toward crediting the model with doing more than requesting.

**Evidence:** Quiz 0001, submission s2, items q4 (wording: "the model can only run one tool itself") and q6 ("by the name. If it's called check_calendar it knows that's for the calendar").

**Implications:** This is misconception M4 showing up in wording rather than in a flat wrong answer. Next time tools come up, have Riley say in their own words, separately: what the model outputs when it wants a tool used, and what the program does with that output. If both come back clean, this can close out.
