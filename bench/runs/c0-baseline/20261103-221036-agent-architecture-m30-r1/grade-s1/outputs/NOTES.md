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
- Still mixes up who runs a tool: on quiz 0001 (s1), picked "the model read the calendar itself" and said the model "runs the 3 tools itself" instead of just requesting them (M4, [[0003-the-model-only-requests-a-tool-it-does-not-run-one]]).
- Assumes, unprompted, that a model remembers which tool it picked in earlier sessions on its own (M3, [[0004-assumes-memory-across-sessions-is-automatic]]) - good hook for the upcoming memory lesson.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`): correct on the loop shape and stopping conditions (q1, q3), wrong on who executes a tool (q2, q4, both M4), partial on why a tool result goes back to the model (q5) and on tool selection plus a false memory claim (q6, M3).
  `s2` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
