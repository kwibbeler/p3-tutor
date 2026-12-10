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
- M4 (the model runs a tool's code or fetches data itself, rather than only emitting a request the program runs): shown on quiz 0001 s1, q2 and q4, not yet corrected. See [[0003-the-model-never-runs-a-tool-itself]].
- M3 (automatic memory across sessions): did not pick the matching distractor on q1, but asserted it unprompted in free text on q6 — the belief is still there even though the MCQ recognition isn't fooled by it. See [[0004-no-automatic-memory-across-sessions]].

## Working notes
- Quiz 0001 (the agent loop and tool calling): `submissions/s1.json` graded 2026-12-07 (see `grades/0001-s1.json`) — correct on q1 and q3 (the loop and step limits), wrong on q2 and q4 (M4), partial on q5 (incomplete) and q6 (M3 surfaced in free text).
  `submissions/s2.json`, taken four days after the agent-loop session as spaced practice, is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  M3 above is directly relevant here and should be named early in that lesson.
