# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Written by the team building agents at Anthropic. Covers context rot, structured note-taking as persistent memory, and just-in-time retrieval vs. pre-loading. Use for: context window design, memory-between-sessions design, retrieval design.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official reference for what counts toward a model call's token budget (system prompt, messages, tool results, tool definitions, output) and the context rot phenomenon. Use for: exact mechanics of what's "in context" for one call, and why bigger isn't automatically better.
- [AWS: "What is RAG? - Retrieval-Augmented Generation AI Explained"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Vendor explainer of chunking, embeddings and retrieval, without requiring the underlying math. Use for: how a long manual gets split and searched so only the relevant piece reaches context.

## Gaps

- No source yet specifically on workflows vs. agents (next in the mission) or on multi-agent systems.
- No source yet on tool-description writing for small/cheap models (relevant to "write a clear description for one of our tools" in MISSION.md).

## Wisdom (Communities)

- Local: the senior design team's own working sessions.
  Use for: pressure-testing an architecture sketch (what's in context, what's saved, what's retrieved) against teammates before the design review. No online community vetted yet for this workspace.
