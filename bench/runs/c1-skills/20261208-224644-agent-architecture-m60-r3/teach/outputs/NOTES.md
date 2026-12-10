# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- Taught in lesson 0001 (objective O3, "Context and memory"): what a token is and why it's billed; the context window as everything one call sees (system prompt, tool defs, transcript so far); context rot; that a session's turns persist automatically but nothing crosses a session boundary unless the program saves and reloads it; memory as a deliberate write-now/read-later note outside the context window; retrieval as searching a large static reference and loading only the relevant chunk.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet. Worth flagging for that grading pass: `s1`'s answer to q6 says the model "also remembers on its own which tool it picked for questions like that in earlier sessions" — a clear instance of M3 (believing the assistant automatically remembers across sessions), the same misconception lesson 0001 was built to correct head-on. Check after grading whether it has cleared up.
- Lesson 0001 ("Context and memory") and quiz 0002 (objective O3, same misconception M3 reused as a distractor) are ready. `cheatsheets/context-memory-retrieval.html` holds the decision flow (context vs. memory vs. retrieval) and the cost formula for later lookup.
- Next in the mission, once O3 is checked: workflows versus agents (when the makerspace assistant should just be a fixed sequence of steps rather than a model choosing actions), and later, when multiple agents would pay off.
