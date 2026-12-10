# Agent architecture Resources

## Knowledge

- [Article: "Building Effective Agents" (Anthropic)](https://www.anthropic.com/research/building-effective-agents)
  Defines workflows (code owns the control flow, LLMs and tools run on predefined paths) versus agents (the model owns the control flow, deciding its own steps and when to stop), and argues for starting with the simplest solution and only adding agentic flexibility when the task actually needs it. Use for: O4 (workflows vs. agents, when a fixed workflow is the better choice), and later for composing workflow patterns (prompt chaining, routing, orchestrator-workers) if the mission needs them.

## Gaps

- No source yet on context management or retrieval over long documents, which the mission's manual-search tool will need next.
