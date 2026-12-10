# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Explains the context window as a limited, shared resource ("context rot"), compaction/summarization, just-in-time retrieval versus pre-loading, and note-taking as memory outside the context window. Use for: O3, and any later lesson on long-running or multi-step agents.
- [Docs: "Context windows" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The precise mechanics: what counts toward the context window (system prompt, every message, tool results, tool definitions, output), how it accumulates turn by turn, and that a bigger window is not automatically better. Use for: defining "token" and "context window" precisely, and for cost/budget questions.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Shows memory as files that persist between sessions, written and read back deliberately by the program, with the agent checking its memory directory before starting a task. Use for: "notes as memory" and what the makerspace assistant needs to save between visits (e.g. training status).
- [Docs: "Retrieval Augmented Generation (RAG)" (Cohere Docs)](https://docs.cohere.com/docs/retrieval-augmented-generation-rag)
  Plain definition of RAG: search an external source for the relevant piece, then put only that piece in context, rather than the whole document. Use for: how the assistant should use long machine manuals.

## Wisdom (Communities)

- [Claude Developers community](https://claude.com/community)
  Official community for people building with Claude: project sharing, architecture discussion, and a question-of-the-week thread. Use for: sanity-checking the makerspace assistant's design before the team's design review.

## Gaps

- No source yet specifically on choosing between a fixed workflow and an agent, or on when splitting work across multiple agents pays off (mission items 4 and 5). Search for this before teaching those objectives.
