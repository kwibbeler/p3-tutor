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
- Tokens, context windows, memory, and retrieval were taught in lesson 0001 (2026-12-08) but not yet evidenced by a quiz or a conversation; treat as covered, not yet known, until quiz 0002 is graded.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
  Flag for that grading pass: `s1`'s answer to q6 said the model "also remembers on its own which tool it picked for questions like that in earlier sessions" — a misconception (the model does not remember across sessions on its own; nothing persists unless the program writes it to memory and reads it back) that lesson 0001 (2026-12-08) directly teaches against. Worth checking whether it resurfaces in quiz 0002.
- Lesson 0001 (2026-12-08), `lessons/0001-context-and-memory-in-agents.html`, taught objective O3 (context window, what's kept between steps/sessions, retrieval and memory) as a 60-minute lesson. Quiz 0002 and its key are ready. A cheat sheet (`cheatsheets/0001-context-and-memory.html`) covers the decision table for later reference.
- Next in the mission after O3: writing a tool description (ties to quiz 0001 q6, which already touched this) and arguing fixed workflow vs. agent.
