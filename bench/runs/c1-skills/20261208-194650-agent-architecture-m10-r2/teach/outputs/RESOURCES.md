# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Anthropic's own engineering writeup on the context window, context rot, working memory, structured note-taking, and just-in-time retrieval. Use for: objective O3 (context and memory) and anything later on long-running or multi-session agents.
- [Claude Docs Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Short, precise definitions from Anthropic: context window, tokens, RAG, LLM, MCP. Use for: pinning down exact wording of a term the first time it comes up.
- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  How turns accumulate in the window across a session and how that drives token cost; also covers overflow behavior and compaction at a level beyond this workspace's current scope. Use for: the cost-per-turn argument in O3, and later if token budgeting comes up.

## Wisdom (Communities)

- [Claude's developer community](https://claude.com/community)
  Anthropic's own hub for builders. Use for: comparing real agent designs (context, retrieval, memory choices) once there is a working prototype to discuss, not for general homework help.
