# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for lesson 0001 (O3). Covers the context window as an "attention budget," context rot, compaction, structured note-taking as memory outside the context window, and just-in-time retrieval (progressive disclosure). Use for: any question about what an agent keeps, forgets, or should deliberately persist.
- [Docs: "Context windows" (Claude Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window as "working memory" for one call, what counts toward it, how turns accumulate call by call, and overflow behavior. Use for: precise definitions, token accounting, or sizing a run's cost.
- [Docs: "Memory tool" (Claude Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Concrete, client-side design for notes: file-style create/read/update/delete operations that persist across sessions, plus a multisession pattern (progress log, checklist, end-of-session update) for work that spans many sessions. Use for: designing how the makerspace assistant should save and reload per-student facts like training status.

## Wisdom (Communities)

- [Claude Developers Discord](https://discord.com/invite/6PPFFzqPDZ)
  Official community linked from claude.com/community; real-time discussion with developers building on Claude. Use for: sanity-checking an agent design (such as a retrieval-versus-notes split) before a design review.
- Note: a search for "Anthropic developer Discord" also surfaces a fake invite link reported as a crypto-phishing site; always use the link above, confirmed directly from claude.com/community, not one copied from a search result.
