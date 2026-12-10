# Agent architecture resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3. Defines context as the tokens sampled by the model, explains "context rot" (accuracy drops as token count grows), and lays out the three fixes: compaction, structured note-taking (memory outside the context window), and sub-agent architectures that return condensed summaries. Use for: context window, memory, retrieval-as-progressive-disclosure.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official mechanics: the context window holds the whole request (system prompt, every message, tool results, tool definitions) plus the output; each turn's input and output become part of the next turn's input; no state persists in the model between API calls. Includes the turn-accumulation diagram. Use for: what counts toward the window, why cost grows with history.
- [Claude Platform Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official pattern for notes-as-memory: an agent checks a memory directory before starting work, reads back files it wrote in earlier sessions, and records progress before a session ends (the "multisession software development pattern"). Use for: how memory is just files read and written outside the model, read back on demand ("just-in-time" retrieval).

## Wisdom (Communities)

- [Claude community](https://claude.com/community)
  Anthropic's official developer community (Discord): real-time help and project sharing with other people building agents. Use for: sanity-checking a context/memory design, such as whether to use a memory file or a retrieval tool for the makerspace assistant, before the design review.
