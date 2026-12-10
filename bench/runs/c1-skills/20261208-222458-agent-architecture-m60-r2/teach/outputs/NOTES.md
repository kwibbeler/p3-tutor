# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not yet shown (no quiz evidence) whether the context-window, retrieval and memory material from lesson 1 (`lessons/0001-context-and-memory.html`, objective O3) actually stuck; quiz 0002 is ready but unsubmitted.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling, O1/O2) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Taught objective O3 (context window; what's kept between steps and sessions; retrieval and notes as memory) as a 60-minute lesson, `lessons/0001-context-and-memory.html`. Covered: the context window's contents and cost, the loop's resending mechanism and context rot, the session boundary, pre-loaded vs. just-in-time retrieval, notes-as-memory (with a sufficient-statistic analogy for the stats background), and a three-question decision framework (context vs. retrieval vs. memory) tied directly to the mission's design-review goal. Quiz 0002 and its key are ready; not yet taken.
- Quiz 0001 still needs grading before its misconception evidence can inform later sessions.
- Next in the mission, once O3 is checked: workflows vs. agents (when a fixed workflow beats an agent) and multi-agent systems (when splitting work across agents pays off).
