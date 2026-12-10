# Agent Architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic Engineering, Sept 2025)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 0001 (O3). Covers the context window as a finite "attention budget," context rot, structured note-taking as agentic memory, compaction, and just-in-time vs. preloaded retrieval. Use for: anything about what an agent keeps in context vs. memory, and long-horizon task strategies (compaction, note-taking, sub-agents).
- [Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Exact mechanics of what counts toward a call's context window (system prompt, messages, tool results, tool defs, output), token accounting, and the multisession state-artifact tip. Use for: precise definitions and token/cost accounting questions.
- [Glossary (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Short, citable definitions: token, context window, RAG, fine-tuning, LLM, latency. Use for: checking exact wording before a design review.
- [Embeddings (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/embeddings)
  Defines text embeddings, nearest-neighbor/cosine-similarity retrieval, and rerankers, with a worked query-vs-documents example. Use for: explaining how retrieval actually finds the relevant manual chunk.

## Wisdom (Communities)

- [r/LLMDevs](https://www.reddit.com/r/LLMDevs/)
  Community for people building LLM-based products: RAG pipelines, agent orchestration, production retrieval and memory setups. Use for: sanity-checking the makerspace assistant's context/memory/retrieval design once it's sketched out.

## Gaps

- No source yet on workflows vs. agents, or when to split work across multiple agents (mission bullets 4 and 5). Needed before those lessons.
- No source yet comparing concrete token pricing; lesson 0001 used an illustrative, clearly-labeled hypothetical number for the preload-vs-retrieve cost comparison rather than a real price, since exact current pricing wasn't verified. Worth sourcing real numbers before the design review if the budget argument needs to cite an actual dollar figure.
