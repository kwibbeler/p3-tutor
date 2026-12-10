# Agent architecture Resources

## Knowledge

- [Anthropic: "Effective context engineering for AI agents"](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3. Defines the context window precisely ("the set of tokens included when sampling from an LLM"), explains *context rot* (accuracy drops as token count grows, because attention is a limited budget), and lays out compaction, structured note-taking, and just-in-time retrieval as the three ways agents cope with a limited window. Use for: anything about what's in the window, why bigger isn't automatically better, and how agents persist state outside it.
- [AWS: "What is Retrieval-Augmented Generation (RAG)?"](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  Secondary source for O3. Plain explanation of the chunk → embed → retrieve → augment pipeline, and why it beats both retraining a model and stuffing a whole document into the prompt. Use for: the mechanics of retrieval and why it's cheaper and more current than the alternatives.

## Wisdom (Communities)

- [Claude Developers Discord](https://discord.com/invite/6PPFFzqPDZ) (linked from [claude.com/community](https://claude.com/community))
  Real-time help and project sharing with other developers building agents on Claude. Use for: sanity-checking a context/memory/retrieval design for the makerspace assistant against what other builders have hit.

## Gaps

- No source yet on sizing a model-usage budget in dollars per request for a small side project (Riley's sponsor-funded budget constraint). Worth finding before the architecture design review.
