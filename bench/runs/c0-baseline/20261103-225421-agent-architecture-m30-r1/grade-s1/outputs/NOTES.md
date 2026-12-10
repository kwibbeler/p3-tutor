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

## Misconceptions still open
- M4 (the model runs a tool's code or reads a system itself, rather than only requesting it): shown twice in quiz 0001 submission s1 (q2 and q4), surviving the agent-loop lesson. The context/memory lesson should keep stating this split explicitly (learning record 0003).
- Assumes a model remembers things across sessions on its own (quiz 0001 s1, q6: "it also remembers on its own which tool it picked... in earlier sessions"), the same shape as the automatic-memory distractor in q1. This is the exact gap the upcoming context-and-memory lesson should open with.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, graded in `grades/0001-s1.json`, and `submissions/s2.json` four days later from memory, as spaced practice, still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
