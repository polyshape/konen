# Context and history

Konen keeps two kinds of history during a session. Transcript history contains completed turns, and provider history holds the state engines can use to continue earlier exchanges. You can review the transcript and choose how many earlier turns Konen uses as context.

## Transcript rounds and history

Konen adds one transcript round to the session's transcript history for each completed turn. A transcript round contains the agent identifier, prompt, response, start and completion times, and metadata. Konen numbers turns in order from 1 across all agents in the session.

Suppose `philosopher` responds on the first turn and `ai_scientist` responds on the second. Enter `/turn 2` to review the prompt and response from the AI scientist's turn.

## Provider rounds and history

When an engine returns provider continuation state, Konen adds a provider round to the session's provider history. The provider round links that state to the transcript round for the same turn.

The GPT and Gemini engines keep an identifier returned by the provider and can send it with a later request. The Claude and Kimi engines keep the user and assistant messages they can send again to continue the exchange.

Konen tracks continuation state by agent, engine, and model. Enter `/provider status` to see a summary of the provider rounds in the session. The summary shows the agent, engine, and model for each round.

## Selecting and inspecting history

By default, Konen uses all earlier turns in the session as context. Enter `/history-limit` to check the current limit. Enter `/history-limit 2` to include only the two most recent completed turns as context. Use `/history-limit 0` to omit transcript history from the context, or `/history-limit all` to restore the default.

Use `/history` to display the full transcript or `/turn 2` to display a single turn. Add `metadata` at the end of a `/history` or `/turn` command to include metadata for the turns shown.

| Command | Turns shown |
| --- | --- |
| `/history last 2` | The two most recent turns |
| `/history turns 1 3` | Turns 1 and 3 |
| `/history agent philosopher` | Turns with the philosopher |
| `/history agents philosopher ai_scientist last 2` | The two most recent turns with either agent |
