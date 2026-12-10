# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Practitioner writeup on treating context as a finite, costly resource: context rot, just-in-time retrieval over pre-loading, and structured note-taking for memory across long tasks. Use for: context window limits, retrieval, notes/memory (O3).
- [Anthropic: "Building effective agents"](https://www.anthropic.com/research/building-effective-agents)
  Frames an agent as a base model plus augmentations (tools, retrieval, memory) rather than one call trying to hold everything; also the source for the agent-loop framing used earlier. Use for: how retrieval and memory relate to the core loop (O1, O3).
- [GeeksforGeeks: "Tokens and Context Windows in LLMs"](https://www.geeksforgeeks.org/artificial-intelligence/tokens-and-context-windows-in-llms/)
  Plain explanation of what a token is, the token-to-word ratio, and why context size drives cost. Use for: the arithmetic behind "why context costs money" (O3).

## Wisdom (Communities)

- [r/AI_Agents](https://www.reddit.com/r/AI_Agents/)
  Largest dedicated agent-building subreddit (~470K members); daily discussion of agent architecture, tooling, and real design tradeoffs. Use for: sanity-checking design choices (memory, retrieval, workflow-vs-agent splits) against what other small-budget builders are doing.

## Gaps

- No source yet specifically on when to use a fixed workflow instead of an agent, or on splitting work across multiple agents (mission success criteria 4 and 5) &mdash; needed for later sessions.
