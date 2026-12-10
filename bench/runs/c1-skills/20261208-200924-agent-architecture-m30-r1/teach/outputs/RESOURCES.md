# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  The team that builds Claude's agent tooling, on context as a scarce resource, context rot, compaction, structured note-taking and sub-agents, and just-in-time vs. pre-loaded retrieval. Use for: anything to do with what belongs in context, what should be memory, and how to manage a long-running agent's state.
- [Tensormesh: "LLM Context Window: What It Is and What It Really Costs"](https://tensormesh.ai/learn/llm-context-window/)
  Plain-language treatment of what a context window holds, the token-to-word ratio, and why cost and memory requirements scale with every token in the window, not just new ones. Use for: explaining tokens, context window size, and cost tradeoffs to the team.
- [Databricks: "End-to-end RAG workflow"](https://www.databricks.com/blog/rag-workflow)
  The five-stage retrieval-augmented-generation pipeline (ingest, chunk and embed, retrieve, augment, generate), what embeddings and chunking are, and why retriever quality dominates RAG output quality. Use for: designing how the assistant searches the machine manuals.

## Wisdom (Communities)

- [Claude's developer community](https://claude.com/community) (Discord and forum)
  Official channels for people building with Claude, including agents and tool use. Use for: sanity-checking a context, memory or retrieval design choice against other builders before a design review.

## Gaps

- No source yet specifically on sizing a memory store (file vs. database) for a small, low-traffic assistant like the makerspace project; revisit when the design moves from concepts to an implementation choice.
