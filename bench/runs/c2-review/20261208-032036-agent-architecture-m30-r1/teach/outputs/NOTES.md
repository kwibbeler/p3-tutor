# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Covered but not yet confirmed by evidence: tokens, the context window, session boundaries, retrieval and structured notes (lesson 0001, `lessons/0001-context-and-memory.html`, quiz 0002 ready). The lesson used a RAM-vs-disk analogy for session boundaries, drawing on Riley's CS background.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- In `submissions/s1.json` q6, Riley wrote that the model "remembers on its own which tool it picked for questions like that in earlier sessions" — the automatic-cross-session-memory misconception (M3). This directly motivated lesson 0001's emphasis on sessions starting with an empty context; worth checking whether it has cleared when s1/s2 are graded, and how quiz 0002 q2 (the same misconception, a different scenario) comes out.
- Next in the mission after context and memory: writing a tool description, and deciding workflow versus agent for a given piece of the assistant.
