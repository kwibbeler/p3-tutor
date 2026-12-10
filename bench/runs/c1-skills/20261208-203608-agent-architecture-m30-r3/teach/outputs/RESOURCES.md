# Agent architecture: Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 1 (O3). Explains context rot, structured note-taking as agent memory, and just-in-time retrieval. Use for: anything about what to keep in context versus what to save or retrieve.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward the token budget (system prompt, messages, tool results, tool defs), context window sizes by model, and compaction. Use for: precise claims about what's in a call's input, and cost-relevant details.
- [AWS Prescriptive Guidance: "Understanding Retrieval Augmented Generation"](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/what-is-rag.html)
  Vendor-neutral-enough explanation of the RAG pattern (embed, store, search, inject into prompt) behind manual search. Use for: explaining retrieval mechanics, and the production components (vector databases, embeddings) if the makerspace project grows into needing them.

## Wisdom (Communities)

- [Claude's developer community](https://claude.com/community) (Discord and r/ClaudeAI)
  Official Anthropic-linked spaces for developers building with Claude. Use for: sanity-checking a memory or retrieval architecture before a design review.

## Gaps

- No source yet specifically on choosing between a fixed workflow and an agent, or on when splitting work across multiple agents pays off (next in the mission, likely objectives O4/O5).
