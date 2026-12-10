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

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet. Grade it before piling on quiz 0002 — flagged by the lesson-reviewer too.
- Taught `lessons/0001-context-window-and-memory.html` (objective O3, 10 minutes): the context window as everything a model call reads (bounded by a token limit, costs money, "context rot" past a point); context grows step-by-step within one session but nothing crosses a session boundary by default; retrieval (fetch only the relevant piece on demand) and notes/agentic memory (write outside the context window, read back later) as the two fixes. Quiz 0002 and its key are ready, and a cheat sheet is at `cheatsheets/0001-context-and-memory.html`.
- Introduced two misconception ids for O3, used in `keys/0002.json`: **M3** &mdash; believing the assistant automatically remembers things across sessions (or that cross-session memory means retraining the model). **M4** &mdash; believing that loading an entire document into context every time is the safe default, rather than retrieving just the relevant piece. Neither is confirmed fixed yet; watch quiz 0002 and future tutoring for evidence either way.
- Next in the mission, after O3 is checked: workflows vs. agents (when a fixed pipeline beats an agent loop), and when splitting work across multiple agents pays off.
