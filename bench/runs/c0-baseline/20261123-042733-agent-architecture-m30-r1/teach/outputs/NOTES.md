# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Taught, not yet checked: tokens, the context window, what accumulates within one request versus what's thrown away between separate sessions, memory as a deliberately saved-and-reloaded record, and retrieval as search-then-insert-the-match (lesson 0001, objective O3). Quiz 0002 is ready to check this.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 0001 (`lessons/0001-context-and-memory-in-agents.html`, objective O3, 30 minutes) covers the context window, within-request accumulation versus between-session loss, memory, and retrieval, tied to the makerspace assistant's manuals and training records. Quiz 0002 and key 0002 are ready; not yet taken.
- Cheat sheet `cheatsheets/0001-context-memory-retrieval.html` holds the terms and a decision flow (accumulation vs. retrieval vs. memory) for later reference.
- New misconception ids introduced in quiz/key 0002, for reuse in later quizzes: `M7` (believing more context, or a whole document in context, is simply better/safer than retrieving just the relevant part) and `M8` (believing each step within a single request wipes or replaces earlier context, rather than it accumulating). `M3` (automatic memory of every earlier conversation, from quiz 0001) is also central to O3 and reused in key 0002's q1 and q3.
- Next in the mission, once O3 is checked: workflows versus agents (when a fixed sequence beats a loop) and when splitting work across multiple agents pays off. `RESOURCES.md` currently has no source for either; search before teaching them.
