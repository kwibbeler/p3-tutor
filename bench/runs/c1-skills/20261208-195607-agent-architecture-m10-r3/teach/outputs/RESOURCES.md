# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 0001 (O3). Defines context rot, the attention-budget framing, just-in-time retrieval, and structured note-taking as memory. Use for: context window limits, retrieval design, memory design.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Precise, vendor-neutral-in-spirit technical definition of what counts toward a context window and how tokens are counted. Use for: exact mechanics of what's "in context" for a given call.
- [PromptHub: "Retrieval Augmented Generation for Beginners"](https://www.prompthub.us/blog/retrieval-augmented-generation-for-beginners)
  Gentler, example-heavy walk through retrieval (RAG) for a learner new to the idea. Use for: extra worked examples of retrieval beyond the lesson.
- [Anthropic: "Building effective agents"](https://www.anthropic.com/engineering/building-effective-agents)
  Frames retrieval, tools, and memory as the three augmentations that turn a model into an agent; also the natural source once the mission turns to workflows vs. agents and multi-agent design. Use for: the overall architecture framing, not just O3.

## Wisdom (Communities)

- [Claude Developer Discord](https://discord.com/invite/anthropic)
  Active builder community discussing real agent design trade-offs, including context and memory. Use for: sanity-checking an architecture decision against what other builders have hit.
