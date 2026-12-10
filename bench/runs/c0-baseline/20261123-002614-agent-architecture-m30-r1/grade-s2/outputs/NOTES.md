# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- The program runs each tool and feeds the result back into the model's next input as a separate model call; the model only ever requests a tool, it does not run one (learning record 0003), confirmed on quiz 0001 s2.
- Tool choice, at least at a basic level: Riley can say the model picks a tool from the description it's given, though on quiz 0001 s2 (q6) leaned on the tool's name alone rather than its full description (name + purpose) — worth reinforcing, not yet a clean full-credit answer.

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.
- Still slips into saying the model "runs" a tool when writing quickly, even when the underlying reasoning (quiz 0001 s2, q4) is otherwise correct — a wording habit to correct, not a belief to re-teach.

## Misconceptions to work on
- M6 (a stuck agent loop will eventually fix itself, so no stopping condition is needed): shown clearly on quiz 0001 s2, q3 (learning record 0004). Should steer the next lesson on agent loops: cover stopping conditions explicitly before Riley designs the makerspace assistant's loop.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is now graded (`grades/0001-s2.json`); `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
