# Agent Architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Explains why the context window is a limited "attention budget," why accuracy degrades as token count grows ("context rot"), and the two core patterns for going beyond it: structured note-taking (memory outside the context window) and just-in-time retrieval (loading only what's needed, when it's needed). Use for: context window limits, what accumulates across agent steps, memory, retrieval.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The precise contract for what counts toward a model's context window (system prompt, every message including tool results, tool definitions, and the output) and how it grows turn by turn. Use for: the exact definition of a context window and what's "kept between steps."
- [Claude Platform Docs: "Glossary"](https://platform.claude.com/docs/en/about-claude/glossary)
  One- or two-sentence reference definitions of token, context window, and RAG (retrieval augmented generation). Use for: quick, precise term definitions.
- [Claude Platform Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, file-based implementation of memory: Claude reads a memory directory before starting work, writes what it learns to files, and reads those files back in later sessions. Use for: a real example of "notes as memory" and why memory is always something the surrounding program implements, not something the model does on its own.
- [Anthropic Research: "Building effective AI agents"](https://www.anthropic.com/research/building-effective-agents)
  Introduces the "augmented LLM" — a model plus retrieval, tools, and memory — as the basic building block of agentic systems. Use for: connecting context/memory back to the agent loop (O1/O2).

## Wisdom (Communities)

- [Claude Developers Discord](https://discord.com/invite/6PPFFzqPDZ)
  Real-time help and project sharing with developers building agents and tools on Claude. Use for: sanity-checking a context/memory design (e.g., "should this go in a tool result or a memory file?") against people who've shipped similar assistants.
- [r/ClaudeAI](https://www.reddit.com/r/ClaudeAI/)
  Longer-form discussion and project write-ups that stick around for later searching. Use for: reading how others structured memory or retrieval for a long-document assistant before a design review.
