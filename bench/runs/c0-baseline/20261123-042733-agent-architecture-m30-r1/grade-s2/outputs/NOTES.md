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
- Believes a stuck agent will eventually succeed if left running, rather than seeing the need for a step limit (M6, learning record 0003).
- Still blurs "the model requests a tool" with "the model runs it," in wording rather than in flat wrong answers (M4, learning record 0004): describes the model as able to "run" a tool, and says it picks a tool "by the name" rather than by its full description.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is graded (`grades/0001-s2.json`): correct on q1, q2, q5 (the loop, what the model outputs for a tool call, and the result-as-next-input); wrong on q3 (M6, stopping conditions); partial on q4 and q6 (M4, the model-requests-vs-runs line).
  `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
