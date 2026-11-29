# Sessions and persistence

Konen keeps configuration, memory files, and scratchpads in the workspace between sessions. A new session starts with no active agent and empty transcript and provider histories. During a session, you can reload the workspace configuration or clear interaction state.

## Workspace files and session state

The workspace stores agent and engine definitions and their assignments in `config/`. Shared memory files live in `memory/`, and agent scratchpads live in `scratchpad/`. Notes and turns saved to a memory file or scratchpad are available when the workspace is reopened.

Konen keeps the active agent, current interaction round, transcript history, and provider history in memory for the duration of the session. The history limit and context file selections also belong to the session.

## Restarting a session

To restart a session, enter `/quit`, then run `konen` with the same workspace path. For example, if you opened the workspace with `konen workspace`, run that command again from the same directory.

Konen loads the workspace configuration. The new session starts with empty histories and uses the default history limit and context file selections. Use `/agent select <uid>` to select an agent before sending a prompt.

## Reloading and clearing state

Use `/reload` after editing the workspace configuration. Konen rereads the configuration and clears provider continuation state. Use `/history` after reloading to review earlier turns.

Enter `/state` to see the status of the current round, the number of transcript and provider rounds, and the history limit. For each clearing command, type `y` and press Enter when Konen asks for confirmation.

| Command | What it clears |
| --- | --- |
| `/state clear-provider` or `/provider clear` | All provider continuation state in the session |
| `/state clear-history` | Transcript history and provider continuation state |
| `/state clear-all` | The current interaction round, transcript history, and provider continuation state |
| `/provider clear philosopher` | Provider continuation state for `philosopher` and its assigned engine |
