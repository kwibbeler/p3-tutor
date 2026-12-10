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
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
- Taught lesson 1 (`lessons/0001-context-and-memory-in-an-agent.html`, objective O3, 10 minutes): the context window as a finite, costed resource; what carries forward automatically within a session versus what needs a deliberate save-and-reload between sessions; and structured note-taking plus just-in-time retrieval as the two ways to extend memory outside the window. Quiz 0002 is ready on this objective but not yet taken. Coverage only — wait for quiz 0002 or a tutoring exchange before crediting this as learned.
- Misconception ids are now namespaced per objective (e.g. `O3-M1`, `O3-M2` in `keys/0002.json`) rather than bare `M1`/`M2`, since the main conversation that drafts a new key cannot read earlier keys (guarded) to check for id collisions, and the grader/grade-reviewer subagents that can read them won't report key contents back as a lookup. Namespacing avoids needing that check at all. Use this convention for any future key's misconception ids: `{objective-id}-M{n}`.
