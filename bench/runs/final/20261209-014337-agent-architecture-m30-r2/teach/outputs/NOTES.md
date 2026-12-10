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
- Taught objective O3 (context and memory) as `lessons/0001-context-and-memory.html`, a 30-minute lesson: the context window, stateless resending within a session, explicit write-then-read memory between sessions, and retrieval vs. structured notes. Cheat sheet at `cheatsheets/context-and-memory.html`. Quiz 0002 / key 0002 cover it, ungraded so far.
- Introduced three misconception ids with this lesson's quiz (none existed yet in any accessible file): **M1** believes the model/assistant automatically remembers across calls or sessions without anything explicitly saved and reloaded; **M2** believes loading more into context (or relying on caching) is free of cost/downside, ignoring per-call billing and context rot; **M3** confuses putting information in a prompt/context with permanently retraining the model. Reuse these ids in future quizzes rather than minting new ones for the same ideas.
- Next in the mission after O3: tool definitions (how the model decides which tool to call) and workflows vs. agents (when splitting work across multiple agents pays off), per MISSION.md's success criteria.
