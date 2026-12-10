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
- Still mixes up who performs a tool call: twice on quiz 0001 (s1, q2 and q4) answered as if the model itself runs the tool, rather than only requesting it for the program to run (M4). See learning record 0003.
- One-off slip, not yet a pattern: assumed the model remembers which tool it picked in earlier sessions on its own (quiz 0001, s1, q6; M3, same misconception as q1's wrong option).

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`): correct on q1, q3; wrong on q2, q4 (M4, model-does-it-itself); partial on q5 (right "what," missing "why"); partial on q6 (M3 slip in the second half).
  `s2` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
