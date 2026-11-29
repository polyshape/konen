# Memory and scratchpads

Memory files hold shared notes, and each scratchpad holds notes for an individual agent. Both remain in the workspace after a session ends. You can choose which files Konen uses as context and save notes or completed turns to them.

## Shared memory files

Memory files live in the workspace's `memory/` directory. Konen reads these files as UTF-8 text and includes all of them as context on each turn by default.

Use `/memory list` to see paths relative to the workspace root. Give `/memory show` a path relative to `memory/`. For example, if the list shows `memory/research_question.md`, enter `/memory show research_question.md` to read it.

## Agent scratchpads

When you add an agent with `/agent add`, Konen creates `scratchpad/<agent_uid>.md` for it. By default, Konen reads only the active agent's scratchpad on each turn.

Use `/scratchpad list` to see the scratchpad paths and their agent identifiers. Give `/scratchpad show` the agent identifier. For example, `/scratchpad show ai_scientist` displays the contents of `scratchpad/ai_scientist.md`.

## Selecting context files

Use `/memory select` followed by paths relative to `memory/` to choose memory files for the active agent. For example, `/memory select research_question.md` limits the memory context to that file on later turns with that agent. Use `/memory select none` to omit memory files or `/memory select all` to restore the default.

Use `/scratchpad select-next` followed by agent identifiers to choose scratchpads for the next turn. With `philosopher` active, `/scratchpad select-next @active ai_scientist` includes both agents' scratchpads. Use `/scratchpad select-next @none` to omit scratchpads. Konen clears the selection after the turn completes or when the active agent changes.

Enter `/memory select` or `/scratchpad select-next` with no arguments to check the current selection. After a turn, use `/context memory` or `/context scratchpad` to see the files Konen used for that turn.

## Saving notes and turns

To add a line to `memory/report.md`, enter `/memory append report.md`, then type the note at the `Memory text:` prompt and press Enter. Konen creates the file if needed. To add a line to the AI scientist's scratchpad, enter `/scratchpad append ai_scientist` and type the note at the `Scratchpad text:` prompt.

To save the most recent completed turn, enter `/memory append-turn report.md` or `/scratchpad append-turn ai_scientist`. Konen appends the responding agent's identifier, prompt, and response as Markdown. The destination scratchpad can belong to any configured agent.
