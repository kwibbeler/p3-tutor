# Agent Architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Frames context as a finite "attention budget," names context rot, and lays out structured note-taking and just-in-time retrieval as the two core memory patterns for agents. Use for: anything about what belongs in context versus what should be saved or searched externally.
- [Claude Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The mechanics of what counts toward the context window, how it grows turn by turn within a session, and how compaction manages long conversations. Use for: precise claims about token accounting, billing, and session growth.
- [IBM: "What is RAG (Retrieval-Augmented Generation)?"](https://www.ibm.com/think/topics/retrieval-augmented-generation)
  A clear, vendor-neutral walkthrough of the retrieve-then-generate pattern. Use for: introducing retrieval as a concept before tying it to a specific tool like `search_manuals`.

## Wisdom (Communities)

- [Claude developer community](https://claude.com/community)
  Official hub pointing to the Claude Discord and developer forum. Use for: getting feedback on a specific memory/retrieval design (e.g. manual search plus per-student notes) from people building similar agents.

## Gaps

- No source yet on chunking strategy or embedding search specifically (how to split a manual for retrieval). Worth finding before the team has to actually implement `search_manuals`.
