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

## Misconceptions seen
- M4 (believes the model executes tool code itself, not just requests it): recognized correctly in an MCQ (quiz 0001 s2 q2), but resurfaced when asked to produce the explanation herself — "the model can only run one tool itself" (quiz 0001 s2 q4). Holds under recognition, slips under production; watch for this split in future items that ask her to explain rather than pick.
- M6 (a failing loop will eventually succeed if left running longer, even with no change between steps): shown in quiz 0001 s2 q3. Not yet corrected; needs the stopping-condition idea (a step limit exists because more steps only help when something changes between them).
- Not yet a named workspace id: believes a tool is selected by matching the request to the tool's *name* alone, rather than its full description (purpose plus parameters) (quiz 0001 s2 q6, graded partial). Worth a misconception id if it recurs.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `submissions/s2.json` is graded (`grades/0001-s2.json`); `submissions/s1.json` is still ungraded.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
