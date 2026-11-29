# Agent-engine mappings

An agent-engine mapping links an agent identifier to an engine identifier. On each turn, Konen uses the active agent's assignment to find the engine that will generate the response. You can inspect and change these assignments during a session.

## Assigning engines to agents

Use `/mapping assign <agent_uid> <engine_uid>` to assign an engine to an agent. Give the agent identifier first and the engine identifier second. Both must be configured in the workspace.

To give `philosopher` its first engine assignment, enter `/mapping assign philosopher claude_sonnet`. Konen saves the assignment in `config/agent_engine_map.json` and applies it in the current session.

## Changing an assignment

Use `/mapping assign` with a different engine identifier to change an agent's assignment. For example, to switch `ai_scientist` from `gpt_luna` to `claude_sonnet`, enter `/mapping assign ai_scientist claude_sonnet` and, when Konen asks for confirmation, type `y` and press Enter.

To remove the assignment, enter `/mapping unassign ai_scientist` and confirm by typing `y` and pressing Enter. The agent needs an engine assignment before it can respond again. Konen clears the session's provider continuation state after either change.

## Inspecting mappings

Use `/mapping list` to see the assignments for all configured agents. The *Engine* and *Model* columns show the assigned engine's identifier and model name. An agent with no engine assignment has a dash in both columns.

To inspect a single assignment, enter `/mapping show philosopher`. With the assignment from this chapter, the command shows `claude_sonnet` as the engine identifier, `claude` as the model family, and `claude-sonnet-5-5` as the model name.
