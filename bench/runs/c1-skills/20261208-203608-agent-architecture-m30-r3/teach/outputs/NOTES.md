# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Was taught tokens, the context window, memory and retrieval in lesson 1 (O3), but this is untested: no quiz taken yet, so treat it as covered, not known.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Taught lesson 1, `lessons/0001-context-and-memory-in-an-agent.html` (objective O3, 30 minutes): context window as a shared token budget, session reset versus within-session accumulation, memory as a deliberate note written and reloaded, and retrieval as just-in-time loading of the matching manual section. Worked example used the makerspace assistant directly: a training-record check (no agent memory needed, a tool already tracks it live) contrasted with a seating preference (needs agent memory, since nothing else tracks it).
  Quiz 0002 and key 0002 are ready on the same objective; not yet taken.
  Cheat sheet `cheatsheets/0001-context-and-memory.html` holds a short decision flow for "does this fact belong in context, memory, retrieval, or a fresh tool call."
- Next in the mission after this: deciding what should be a fixed workflow versus an agent, and when splitting work across multiple agents pays off.
