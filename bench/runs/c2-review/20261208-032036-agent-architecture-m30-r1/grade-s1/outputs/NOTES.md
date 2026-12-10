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
- Does not yet separate what the model does (emit a tool request or a final answer) from what the program does (run the tool, carry the result back, make it a new model call) — shown twice in quiz 0001 s1 (q2, q4), misconception M4.
- Believes the model has automatic memory across sessions, including of which tool it chose before — quiz 0001 s1, q6, misconception M3 (see learning record [[0003-model-runs-tools-itself-persists]]).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`): correct on the loop structure and stopping conditions (q1, q3); wrong on the model/program boundary (q2, q4, M4); partial on how the result returns to the model (q5, missing the "why") and on tool selection (q6, right on descriptions, wrong on cross-session memory, M3).
  `s2` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
  Teach the model/program boundary explicitly before memory, since M3 (assumed automatic memory) is the exact misconception that teaching memory too early would reinforce.
