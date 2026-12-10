# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Taught, not yet confirmed by a quiz: tokens and the context window (what they limit and why they affect cost), retrieval, and notes as memory (lesson 0001, quiz 0002).
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- In `submissions/s1.json` q6, Riley volunteered that the model "also remembers on its own which tool it picked for questions like that in earlier sessions" — the belief that the model carries memory across sessions without anything being explicitly saved and reloaded. This is the misconception tagged M3 in `keys/0001.json`. It isn't graded yet, so it isn't a confirmed, corrected understanding; lesson 0001 and quiz 0002 (O3) were built to target it directly. Revisit when grading s1/s2 and when grading quiz 0002.
- Lesson 0001 (`lessons/0001-context-and-memory.html`, O3, 10 minutes) covers the context window, what persists between steps vs. between sessions, and retrieval/notes as memory. Quiz 0002 is ready on the same objective.
- Next in the mission after O3 lands: workflows versus agents, and when splitting work across multiple agents pays off.
