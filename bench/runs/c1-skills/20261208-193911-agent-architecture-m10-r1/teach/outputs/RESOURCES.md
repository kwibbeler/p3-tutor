# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Anthropic's own synthesis of why context is a finite, degrading resource ("context rot") and the three techniques (compaction, structured note-taking, just-in-time retrieval) that extend an agent's effective memory. Use for: anything about context window limits, between-session memory, or retrieval.
- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The exact mechanics: what counts toward the window (system prompt, messages, tool results, tool definitions, thinking), current window sizes by model, and overflow behavior. Use for: precise claims about what is and isn't billed or visible to the model on a given call.
- [Claude Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, file-based implementation of notes-as-memory: create/view/edit/delete files outside the context window, read back across sessions. Use for: designing how the makerspace assistant could persist training records or progress notes between visits.

## Gaps

- No source yet specifically on retrieval/RAG implementation choices (chunk size, embedding model selection, vector store options) at a level suited to a first-time implementer. Search this when the mission reaches building the manual lookup, not just explaining the concept.

## Wisdom (Communities)

- [Anthropic's official community page](https://claude.com/community)
  Use for: sanity-checking an agent design (e.g. context/memory architecture) before a design review. Link to this page only — a search for "Anthropic Discord" surfaces fake/phishing invite links impersonating it, so don't follow a bare discord.gg link found elsewhere.
