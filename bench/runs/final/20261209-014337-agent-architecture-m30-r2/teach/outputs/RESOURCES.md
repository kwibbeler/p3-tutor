# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Primary source for O3. Defines context rot (accuracy degrades as token count grows), explains what should stay in the active context window versus what should be referenced by lightweight identifiers between steps, and covers compaction, structured note-taking, and just-in-time retrieval. Use for: the context window, notes-as-memory, retrieval.
- [Anthropic: "The components of agent memory"](https://www.anthropic.com/research/components-of-agent-memory)
  Defines agent memory precisely as knowledge retained between sessions, saved as context read back in later — explicitly distinct from in-context learning within one session. Covers transcripts, memory notes, memory representations (wikis), and injected context, with a concrete Pokémon-playing contrast (43KB of distilled notes vs. 413 redundant files). Use for: what's kept between sessions, why fewer/better notes beat exhaustive logs.
- [Claude Docs: "Context windows"](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Mechanical ground truth for what counts toward a context window (system prompt, tools, every message, the model's own output) and the turn-by-turn diagram showing each turn's input and output becoming part of the next turn's input. Use for: why cost and content both grow turn over turn within one session.
- [Claude Docs: "Pricing"](https://platform.claude.com/docs/en/about-claude/pricing)
  Confirms tokens are billed per input/output million-token rate, that prompt caching lowers (but does not zero out) the cost of resending unchanged content, and that a 900k-token request bills at the same per-token rate as a 9k-token one on long-context models. Use for: why resending history costs money, why "the window is huge, so just paste it all in" is still a bad idea.

## Wisdom (Communities)

- [Claude Developers Discord](https://discord.com/invite/6PPFFzqPDZ) (official invite via [claude.com/community](https://claude.com/community))
  Real-time help and project sharing with other developers building agents. Use for: sanity-checking a memory/retrieval design for the makerspace assistant before the design review.
