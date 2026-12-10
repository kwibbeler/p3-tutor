# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`): correct on q1 and q3 (the loop itself, and why a step limit is the right safeguard), partial on q5 and q6 (right idea, missing or adding a part), wrong on q2 and q4.
  `s2` is not graded yet.
- q2 and q4 both show M4 (believing the model reads data or runs tool code itself, instead of the program doing so between separate model calls) — see learning record 0003. Worth checking directly in the next session rather than assuming the grading fixed it.
- q6 also carried an unprompted, incorrect claim that the model remembers which tool it picked in earlier sessions — the same shape as M3 (automatic memory across conversations), just applied to tool choice instead of chat history. Relevant going into the context/memory topic.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
