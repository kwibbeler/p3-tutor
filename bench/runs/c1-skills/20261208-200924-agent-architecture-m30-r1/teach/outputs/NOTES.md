# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has not met workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Lesson 1 (`lessons/0001-context-and-memory.html`, objective O3) taught the context window, tokens and why they drive cost, what carries between steps within a session versus between sessions, and retrieval and notes as memory. It closes the "token"/"context window" gap noted above and introduces memory and retrieval, tied to the makerspace assistant's two real needs: answering from long manuals (retrieval) and remembering a student's training status across visits (memory). Quiz 0002 is ready but not yet taken, so none of this is confirmed learning yet.
- The lesson leaned on Riley's stats/CS background for the retrieval section, drawing the embedding-similarity-search idea as nearest-neighbor search (like k-NN) over document chunks; worth reusing that analogy family (k-NN, vector distance) in later lessons that touch embeddings or search.
- Next candidates in the mission, once O3 is checked: workflows vs. agents (when to use a fixed pipeline instead of a loop), and tool description design (writing a tool's description so the model picks it correctly).
