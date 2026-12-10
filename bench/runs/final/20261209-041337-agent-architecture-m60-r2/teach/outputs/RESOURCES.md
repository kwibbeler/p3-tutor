# Agent architecture resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own engineering writeup on the context window, context rot, compaction, structured note-taking (memory), just-in-time vs. pre-loaded retrieval, and sub-agent architectures. Primary source for lesson 0001 (O3). Use for: anything about what an agent keeps in context, how it manages a growing transcript, or how it persists memory.
- [Claude Platform Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
  The authoritative source for how tokens are counted and billed on Claude models, model-tier pricing, prompt caching, and long-context pricing. Use for: any real budget calculation for the makerspace assistant — don't guess token/cost figures from memory, look them up here.
- [AWS Prescriptive Guidance: Retrieval Augmented Generation options and architectures](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/introduction.html)
  A vendor-neutral-enough walkthrough of RAG architectures (managed knowledge bases vs. custom retrievers). Use for: picking a concrete retrieval approach once the manual-search design question needs an actual implementation, not just the concept.

## Wisdom (Communities)

- [r/AI_Agents](https://www.reddit.com/r/AI_Agents/)
  Reddit's most on-topic community for agent-building architecture threads: context/memory/retrieval tradeoffs, tool design, and what breaks when an agent runs unattended. Use for: sanity-checking the makerspace assistant's design once it's sketched out, especially the context/retrieval/notes split from lesson 0001.

## Gaps

- No source yet specifically on designing per-student data scoping/privacy for a persisted memory store (the "memory has to be scoped to the right person or it leaks" point in lesson 0001, section 3) — worth searching for when that becomes the active design problem.
- No source yet on workflows vs. agents or multi-agent architectures, since those are later objectives in the mission, not yet taught.
