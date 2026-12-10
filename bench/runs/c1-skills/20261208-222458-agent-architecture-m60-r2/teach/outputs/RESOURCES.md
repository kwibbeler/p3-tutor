# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Anthropic's own engineering writeup on treating the context window as a scarce resource: context rot, compaction, structured note-taking (agentic memory), and the pre-loaded-vs-just-in-time split for retrieval. Use for: anything about O3 (context and memory) — this is the lesson's primary source.
- [Anthropic Platform Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  The exact mechanics: what counts toward the window (system prompt, tool defs, every message, output), how turns accumulate turn by turn, and how this ties to token cost. Use for: precise claims about what one API call actually contains.
- [Anthropic Platform Docs: "Memory tool"](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  A concrete, working example of notes-as-memory: file-based read/write operations an agent uses to persist state across sessions, plus the "multisession pattern" (progress log + checklist each new session reads first). Use for: how to design memory for the makerspace assistant between student visits.
- [Anthropic Platform Docs: "Prompt caching"](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  How a repeated, unchanging prefix (a system prompt, tool definitions) can be billed at a reduced rate on requests after the first. Use for: cost-control questions once context design is settled.

## Wisdom (Communities)

- [Latent Space community](https://latent.space/p/community/)
  Newsletter, podcast and Discord (~11k members) of practicing AI engineers discussing agents, context management and applied design tradeoffs. Use for: sanity-checking a context/memory/retrieval design against what other builders have hit in practice.

## Gaps

- No source yet on multi-agent systems and when splitting work across agents pays off (needed for a later mission objective).
- No source yet specifically on workflows vs. agents as a design choice (needed for a later mission objective).
