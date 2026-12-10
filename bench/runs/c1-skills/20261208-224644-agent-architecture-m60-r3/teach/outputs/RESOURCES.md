# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The primary source for O3. Covers the context window as a finite resource, what persists within a session versus between sessions, structured note-taking as memory, and just-in-time retrieval instead of pre-loading everything. Use for: deciding what the makerspace assistant keeps in context, saves to memory, or retrieves on demand.
- [Anthropic Docs: "Context windows"](https://docs.claude.com/en/docs/build-with-claude/context-windows)
  The exact mechanics of what counts toward the context window (system prompt, tool definitions, every message and tool result), how tokens accumulate turn by turn, and context rot. Use for: explaining why cost and accuracy both depend on what's in context.
- [Anthropic Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, implementation-level look at an agent reading and writing files that persist across separate conversations, entirely outside the context window. Use for: designing how the assistant remembers a student's training status between visits.
- [Anthropic: "Contextual retrieval in AI systems"](https://www.anthropic.com/engineering/contextual-retrieval)
  Deeper, more technical treatment of making retrieval over long documents more accurate (chunking with context, embeddings, reranking). Use for: later, once a basic retrieval step over the machine manuals is working and needs tuning.
- [Anthropic Docs: "Pricing"](https://platform.claude.com/docs/en/about-claude/pricing)
  Current per-model token prices and a worked cost example. Use for: any calculation of what a design choice (loading a whole manual vs. retrieving a chunk) actually costs against the sponsor's small budget.

## Wisdom (Communities)

- [Claude's developer community](https://claude.com/community)
  Official community for people building with Claude. Use for: sanity-checking design decisions, like where to draw the line between a memory file and a retrieval index, against what other builders have tried.

## Gaps

- No source yet specifically comparing memory-tool-style file persistence against a database-backed approach for per-student state; revisit when the makerspace team chooses its storage layer.
