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
- Taught O3 (context and memory) as `lessons/0001-context-and-memory.html`, a 30-minute lesson: the context window's four components, within-session vs. between-session persistence, notes-as-memory (write now, retrieve-via-tool later), and retrieval/RAG for the manuals. Quiz `quizzes/0002.json` / key `keys/0002.json` are ready but not yet taken.
- New misconception id introduced for this quiz bank: **M7** = believing more context is always free or strictly better (no cost or context-rot downside to stuffing everything in). Reused **M3** (already defined from quiz 0001: automatic memory of every earlier conversation) for the between-sessions misconception, since it's the same underlying idea.
- `lessons/` and `cheatsheets/` and `RESOURCES.md` did not exist before this session; created them. O1/O2 (the agent loop) were taught directly in chat, not as a saved lesson file, so lesson 0001 is the first lesson file even though it's the third objective covered.
