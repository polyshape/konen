# AI teams

An AI team consists of all the agents configured in a workspace. You change the team by adding or removing agents. On each turn, Konen gives the active agent the team context, which contains the identifier, name, and description of every agent on the team.

## The team of configured agents

When you open a workspace, Konen loads the team from `config/agents.json`. Each entry in the `agents` object defines one agent on the team.

Suppose the team has two agents with identifiers `ai_scientist` and `philosopher`, both with engine assignments. Use `/agent list` to see their identifiers in the *Agent* column.

Enter `/agent select philosopher`, then run `/agent list` again. The *Agent* column now shows `* philosopher`, with the asterisk marking the active agent.

## Changing the team

Use `/agent add` and `/agent remove` to change which agents are on the team. Konen updates the team in the current session as part of either command.

To revise an agent's role, edit its description in `config/agents.json`. For example, you could change the description for `philosopher` to focus on the assumptions behind an experiment. After saving the file, enter `/reload` at the Konen prompt to apply the change.

## Team context

Team context tells the active agent which agents are on the team and what their roles are. If you send a prompt to `philosopher` in the two-agent workspace, Konen sends the identifiers, names, and descriptions of both agents to the philosopher's engine.

After the turn, enter `/context team` to see the team context Konen used. If you revise a description and run `/reload`, send another prompt before using `/context team` to check the revised description.
