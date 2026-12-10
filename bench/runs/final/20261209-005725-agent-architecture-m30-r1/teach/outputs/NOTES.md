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
  Neither attempt has been graded yet.
- Lesson 1, `lessons/0001-context-and-memory.html` (objective O3: context window, what's kept within a run vs. across sessions, retrieval, notes as memory), is written, with quiz 0002 / key 0002 ready and ungraded.
- Misconception ids introduced in `keys/0002.json`: M1 = believes the model (or its context) persists automatically across separate calls or sessions without anything being saved and reloaded; M2 = believes a large enough context window removes the need for retrieval; M3 = believes static/repeated content (e.g. a system prompt) costs nothing to resend each call.
- Next in the mission, after O3: workflow-vs-agent (when a fixed pipeline beats a loop) and writing a clear tool description, both still untaught; multi-agent splitting comes after that.
