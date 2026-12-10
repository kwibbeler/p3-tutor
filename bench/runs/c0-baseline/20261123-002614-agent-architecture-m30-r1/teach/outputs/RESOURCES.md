# Agent architecture: Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Explains context rot (why longer context can mean worse answers), just-in-time retrieval (fetching a reference by a lightweight pointer instead of preloading it), and structured note-taking (writing progress to files outside the context window so it survives a reset). Use for: deciding what belongs in context now, what to retrieve on demand, and what to save as a note.
- [Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The formal definition of a context window ("working memory" for one call), what counts toward it (system prompt, tool definitions, messages, tool results, output), and how it accumulates turn by turn within one conversation. Use for: the token-accounting and cost side of context, and precise wording for what "counts."
- [Memory tool (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, ready-made example of "notes as memory": the model requests file reads/writes against a `/memories` directory your program controls, so information survives a session's end without staying in the context window. Use for: seeing one real implementation of the save-now-load-later pattern; not required reading to pass the quiz.

## Wisdom (Communities)

- [Claude developer community](https://claude.com/community)
  Anthropic's official community for people building with Claude's API. Use for: sanity-checking a context/memory design (what to retrieve vs. what to persist) against what other small teams have actually shipped.
