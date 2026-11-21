# AI agents

An AI agent has a role in an investigation. Each agent has an identifier you use to refer to it in Konen commands. During a session, you can add agents to the workspace, remove them, and select the agent that receives your prompts.

## Roles and identifiers

An agent has a name and a description. The name is the agent's human-readable label. Konen includes the description in the context it sends to the model. The description defines the agent's role in the investigation.

Each agent also has an identifier that is unique within the workspace. An identifier can contain lowercase letters from `a` to `z`, digits, underscores, and hyphens. Konen commands use the identifier. Suppose the `agents` object in `config/agents.json` contains the following entry.

```json
{
  "ai_scientist": {
    "name": "AI scientist",
    "description": "Propose experiments to test possible signs of AI consciousness."
  }
}
```

The agent's identifier is `ai_scientist`, and its name is `AI scientist`. Its description gives it the role of proposing experiments to test possible signs of consciousness. At the Konen prompt, enter `/agent show ai_scientist` to see the agent's name and description.

## Adding and selecting an agent

Use `/agent add` to add an agent to the workspace. Konen asks for the agent's identifier, name, and description. Suppose the workspace already has an engine with the identifier `gpt_luna`. Add the AI scientist from the preceding subsection as follows.

```text
konen> /agent add
Agent UID: ai_scientist
Agent name: AI scientist
Agent description: Propose experiments to test possible signs of AI consciousness.
```

Konen saves the agent in `config/agents.json` and creates `scratchpad/ai_scientist.md`. Use `/agent list` to see the identifiers, names, and descriptions of the configured agents.

An agent needs an engine assignment before you can select it. Assign `gpt_luna` to `ai_scientist`, then select the agent.

```text
/mapping assign ai_scientist gpt_luna
/agent select ai_scientist
```

The Konen prompt changes to `konen[ai_scientist]>`. The AI scientist is now the active agent and receives the prompts you enter.

## Removing an agent

To remove the AI scientist, enter `/agent remove ai_scientist` at the Konen prompt. After you confirm, Konen removes the agent from `config/agents.json` and its engine assignment from `config/agent_engine_map.json`.

Konen keeps `scratchpad/ai_scientist.md` by default. To delete the scratchpad along with the agent, use `/agent remove ai_scientist scratchpad`.

If the AI scientist was the active agent, the Konen prompt returns to `konen>`. Select another agent before sending your next prompt.
