# Agent architecture Resources

## Knowledge

- [Article: "Building Effective Agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
  Defines workflows ("LLMs and tools orchestrated through predefined code paths") versus agents ("LLMs dynamically direct their own processes and tool usage"), and when each fits. Use for: O4 (workflows vs. agents, control flow, when a fixed workflow beats an agent) and later, the named workflow patterns (prompt chaining, routing, evaluator-optimizer, orchestrator-workers) for the multi-agent part of the mission.

## Gaps

- No source yet on context/memory/retrieval for long manuals, which NOTES.md has queued as the next teaching topic.
- No source yet on multi-agent splitting (when several agents pay off), which the mission also asks Riley to be able to argue.
