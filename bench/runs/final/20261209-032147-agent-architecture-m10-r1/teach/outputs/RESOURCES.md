# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for objective O3 (context window, steps vs. sessions, retrieval, notes/agentic memory, compaction, "context rot"). Use for: anything about what to put in context, when, and how an agent remembers across sessions.
- [IBM: "What is RAG (Retrieval Augmented Generation)?"](https://www.ibm.com/think/topics/retrieval-augmented-generation)
  Vendor-neutral-ish explainer of the index-then-retrieve mechanics behind retrieval. Use for: designing how the makerspace assistant indexes and searches its manuals.
- [Redis: "LLM context windows: what they are & how they work"](https://redis.io/blog/llm-context-windows/)
  More technical pass on tokens and context-window sizes across current models. Use for: budgeting model cost against a small sponsor-provided budget.

## Wisdom (Communities)

- [Claude Developers Discord](https://discord.com/invite/anthropic)
  Official, high-traffic (145k+ members) community for people building agents on Claude; has channels where real agentic-product builders compare context/memory and tool-design choices. Use for: pressure-testing a specific context or memory design once one exists.

## Gaps

- No source yet specifically on "workflows vs. agents" (when a fixed pipeline beats an agent loop) or on when to split work across multiple agents — both are later mission items (see MISSION.md "Success looks like"). Search before teaching those objectives.
