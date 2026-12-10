# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 1 (O3). Defines context rot, compaction, structured note-taking, and just-in-time retrieval as the core techniques for managing an agent's context across a long run and across sessions. Use for: anything about what to keep in context, what to compact, and when to retrieve vs. note.
- [Claude Platform docs: "Pricing"](https://platform.claude.com/docs/en/about-claude/pricing)
  Official, current per-token input/output rates and how prompt caching, batching, and tool-use overhead affect billing. Use for: sizing the makerspace assistant's model-usage budget against a given design.
- [Google Cloud: "What is Retrieval-Augmented Generation (RAG)?"](https://cloud.google.com/use-cases/retrieval-augmented-generation)
  Short, vendor-general explanation of the retrieve &rarr; augment &rarr; generate pipeline, chunking, and why retrieval helps when a knowledge base is too large for a prompt. Use for: the mechanics of answering from long manuals.

## Wisdom (Communities)

- [r/LangChain](https://www.reddit.com/r/LangChain/)
  Active community of people building agents with retrieval and persistent memory. Use for: sanity-checking a chunking strategy for the machine manuals, or how others structure a per-student training record.
