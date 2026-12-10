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
  Neither attempt has been graded yet.
- 2026-12-08: taught objective O3 (context and memory) as `lessons/0001-context-window-and-memory.html`, a 30-minute lesson covering tokens, the context window, cost and context rot, what persists within a run vs. between sessions, and the notes-vs-retrieval decision for the makerspace assistant's two mission needs (training records, long manuals). Quiz 0002 is ready but not yet taken. Introduced misconception ids M1 (model persists memory on its own), M2 (bigger context window has no downside), M3 (swapping notes and retrieval), M4 (only the newest turn is billed), M5 (context rot is a cliff, not a slope) in `keys/0002.json` — these are new, minted because `keys/0001.json` is guarded from the main conversation and no prior M-ids were visible anywhere else; reconcile with `keys/0001.json`'s ids if a future session can read both.
- Next in the mission is fixed workflows vs. agents, then when splitting work across multiple agents pays off (per `MISSION.md`'s "success looks like" ordering).
