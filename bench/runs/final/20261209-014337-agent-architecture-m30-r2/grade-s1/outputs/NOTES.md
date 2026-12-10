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
- Believes the model executes tools itself rather than just requesting them (M4): shown twice, independently, in quiz 0001 s1 (q2, q4). See learning-records/0003-model-runs-tools-itself-misconception.md. Needs direct re-teaching before multi-step or parallel tool calls.
- M3 (automatic memory across conversations) showed up in a second, more specific form in quiz 0001 s1 q6: not just "the assistant remembers past conversations" but specifically "the model remembers which tool it picked for similar questions in earlier sessions." Watch for this framing recurring once memory/retrieval is taught.
- Can state the agent loop's "what" (tool result goes back to the model) but not yet the "why" (it's added to the model's next input so it can decide the next action) — quiz 0001 s1 q5, partial.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s1` is graded (`grades/0001-s1.json`); `s2` is not graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
