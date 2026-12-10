# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Taught, not yet checked by a quiz: tokens and the context window (what counts toward it, why it limits cost and accuracy via context rot), sessions resetting between visits, retrieval, and notes as persistent memory (lesson 0001, objective O3). Quiz 0002 is ready to check this.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- In the ungraded `submissions/s1.json`, Riley's answer to q6 includes an unprompted claim that the assistant "remembers on its own which tool it picked... in earlier sessions" — a possible instance of M3 (automatic memory across conversations), the same misconception the distractor in `keys/0001.json` q1 option b encodes. Lesson 0001 (2026-11-22) addresses M3 directly in its "What resets between sessions" section; worth checking whether it resolves once s1/s2 are graded and in quiz 0002 (q1, q4).
- Lesson 0001 (`lessons/0001-context-and-memory-in-an-agent.html`) and quiz 0002 on objective O3 (context and memory) were written 2026-11-22. Cheat sheet at `cheatsheets/0001-context-and-memory.html`.
