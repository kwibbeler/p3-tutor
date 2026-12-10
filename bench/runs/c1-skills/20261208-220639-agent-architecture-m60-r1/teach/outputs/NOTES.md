# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Taught (2026-12-08, lesson 0001, objective O3): tokens and why they drive cost; the context window as what one call sees; the step-vs-session distinction (context accumulates automatically within a session, empties between sessions unless memory was built); compaction for a session that runs long; retrieval (embeddings, nearest-neighbor search) vs. preloading; notes as memory, distinct from both retrieval and fine-tuning. Not yet confirmed as understood — quiz 0002 checks it.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems (mission bullets 4 and 5 — likely the next lesson after O3 is checked).
- Has no machine-learning background beyond one statistics course; lesson 0001 leaned on that background for embeddings/nearest-neighbor retrieval, which landed well conceptually (not yet tested).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet — grade these before or alongside quiz 0002.
- Lesson 0001 (`lessons/0001-context-and-memory-in-an-agent.html`, O3, 60 min) and quiz 0002 (`quizzes/0002.json`, with key `keys/0002.json`) are ready. Quiz 0002 targets M3 (automatic memory across sessions), M5 (bigger/more context is always better), and M7 (new: treating retrieval or memory as if it were fine-tuning — mistaking an in-context mechanism for permanently retraining the model). Cheat sheet at `cheatsheets/0001-context-and-memory.html`.
- Next after O3 is confirmed: workflows vs. agents, and when to split work across multiple agents (mission bullets 4 and 5).
