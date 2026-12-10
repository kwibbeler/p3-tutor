# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Anthropic engineering's own treatment of the context window as a finite resource, context rot, compaction, structured note-taking (agentic memory), and just-in-time retrieval, with concrete examples from a long-running coding agent and a game-playing agent. Use for: anything about what to keep in context, what to persist, and why bigger context is not automatically better.
- [Claude docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The precise mechanics of what counts toward the context window (system prompt, tools, history, tool results, thinking, response) and current window sizes. Use for: estimating token cost against a small model budget.
- [NVIDIA: "What Is Retrieval-Augmented Generation, aka RAG?"](https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/)
  A short, high-trust explainer of RAG, with the judge-and-law-library analogy and a direct mention of turning manuals into a searchable knowledge base. Use for: retrieval over long reference documents, like the makerspace's machine manuals.

## Wisdom (Communities)

- [Claude Community](https://claude.com/community)
  Anthropic's official hub (Discord and r/ClaudeAI, linked from the page) for people building with Claude, at all skill levels. Use for: describing the makerspace assistant's design and getting outside reactions before a design review.

## Gaps

- No source yet specifically on persistent memory for multi-tenant assistants (per-student records, as opposed to per-conversation memory). Worth searching for when the mission reaches "workflows vs. agents" and the assistant's data model gets designed in more detail.
