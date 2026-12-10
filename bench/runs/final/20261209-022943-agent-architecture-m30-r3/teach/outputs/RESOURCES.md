# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
  Primary source for O3. Defines the context window and "context engineering," explains context rot (why more tokens isn't automatically better), and lays out compaction, structured note-taking (memory), and just-in-time retrieval versus pre-loading. Use for: context window, memory, retrieval.
- [Docs: "Context windows" (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Precise, technical definition of the context window: what counts toward it (system prompt, tools, every message, thinking, output), and how each turn's full history becomes part of the next turn's input. Use for: tokens, what's kept between steps within one session.
- [Docs: "Memory tool" (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Shows concretely how an agent persists notes outside the context window and reads them back in a later session ("multisession pattern": a progress log written at the end of one session, read at the start of the next). Use for: what's kept between sessions, notes as memory.

## Wisdom (Communities)

- [Claude developer community](https://claude.com/community)
  Anthropic's own hub (Discord and forums) for people building with Claude, MCP, and agent workflows; staff show up when APIs change. Use for: sanity-checking a context/memory design for the makerspace assistant against what other builders are actually doing.

## Gaps

- No source yet specifically on retrieval-augmented generation (RAG) mechanics (chunking, embeddings, vector search) beyond the conceptual "retrieve the relevant piece, just in time" framing in the Anthropic context-engineering article. The mission rules out the math inside models, so this may not need filling — revisit if Riley wants to go deeper on how retrieval actually finds the right chunk.
