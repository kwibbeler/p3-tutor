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
- Not yet checked: whether lesson 0001-context-and-memory's content (context window, tokens, statelessness between calls, memory between sessions, retrieval) actually stuck — quiz 0002 covers it.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- 2026-12-08: taught objective O3 (context and memory) as `lessons/0001-context-and-memory.html`, a 30-minute lesson. Covered: the context window and tokens (context rot: bigger isn't automatically better), statelessness between calls within one session (the program resends the whole transcript, not the model remembering), memory between sessions (nothing persists unless a program saves and reloads a fact), and retrieval (searching a stored document for the relevant chunk instead of pre-loading all of it). Used the makerspace assistant (Priya, training records, the laser-cutter/3D-printer manuals) as the running example, and CS analogies (stateless function calls, index lookups) plus one outdoors analogy (training data vs. a day pack) per Riley's stated preferences.
  Quiz 0002 and its key are ready, on the same objective, not yet taken.
  Cheat sheet written: `cheatsheets/context-and-memory.html` (terms + a decision flow for context window vs. tool call vs. memory vs. retrieval).
- Next in the mission, once O3 is checked: likely workflows versus agents (when to use a fixed pipeline instead of a loop) or multi-agent systems, per the mission's remaining success criteria.
