# Interaction and orchestration

Each turn in Konen is an exchange between you and one agent. You select the active agent and decide what to ask, and Konen uses that agent's assigned engine to generate a response. Konen keeps completed turns in the session's transcript history so you can draw on earlier responses when you consult another agent.

## The active agent

A new session starts with no active agent. Use `/agent select <uid>` to choose which agent receives your prompts. The agent must have an engine assignment.

For example, enter `/agent select philosopher`. The Konen prompt changes to `konen[philosopher]>` to show which agent is active. To send the next prompt to the AI scientist, enter `/agent select ai_scientist` first.

## Turns and rounds

When a turn starts, Konen creates an interaction round that holds the context for the turn. It also contains a transcript round, which holds the agent identifier, prompt, response, and metadata. Konen adds the transcript round to the session's transcript history when the turn completes.

If the engine returns provider continuation state, Konen stores it in a provider round linked to the transcript round. Konen can use that state to continue the exchange on a later turn.

## Running a turn

With an agent selected, type a question or instruction at the Konen prompt and press Enter. Konen treats input that starts with `/` as a command. For a turn with `philosopher`, the input might look like this.

```text
konen[philosopher]> What would count as evidence of AI consciousness?
```

Konen sends the prompt and the context for the turn to the active agent's assigned engine. It adds the completed turn to the transcript history and displays the response in a panel labeled with the agent's name and identifier.

## Using earlier agent outputs

By default, Konen uses all earlier completed turns in the session as context for the active agent. This lets one agent build on an earlier response from another agent.

Suppose the exchange with the philosopher above was turn 1. Enter `/turn 1` to review it, then enter `/agent select ai_scientist` to switch agents. At the new prompt, ask the AI scientist to use the philosopher's response.

```text
konen[ai_scientist]> Propose an experiment based on one criterion in the philosopher's response.
```
