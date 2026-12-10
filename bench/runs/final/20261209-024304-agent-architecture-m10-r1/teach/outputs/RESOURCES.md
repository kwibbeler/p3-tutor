# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3. Defines context as a finite resource with diminishing returns, explains "context rot" (accuracy drops as token count grows), and covers structured note-taking and just-in-time retrieval as the two ways agents extend memory beyond the context window. Use for: context window, notes-as-memory, retrieval vs pre-loading.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Precise, current mechanics: what counts toward the context window (system prompt, messages, tool results, tool definitions, output), and how each turn's input/output becomes part of the next turn's input. Use for: the turn-by-turn accumulation diagram, what's kept within one session.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, shipped example of "notes as memory": the model reads and writes files in a `/memories` directory that persists across sessions, built by the surrounding program. Use for: showing that cross-session memory is files the program manages, not something the model does on its own.

## Wisdom (Communities)

- [Claude Discord](https://discord.com/invite/anthropic)
  Anthropic's official developer Discord; has channels for Claude Code, MCP and tool use where builders discuss context and memory design trade-offs. Use for: sanity-checking an architecture decision (e.g. "should this be in context, in a notes file, or retrieved?") against people who've shipped agents.

## Gaps

- No source yet specific to retrieval-augmented generation (RAG) over a technical-manual corpus, which the makerspace assistant will need for its machine manuals. Look for this when teaching the "finding the right page in a long manual" part of the mission in more depth.
