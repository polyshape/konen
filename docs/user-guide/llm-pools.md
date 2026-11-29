# LLM pools

An LLM pool consists of all the engines configured in a workspace. You can add engines to the pool and remove engines that have no agent assignments. Several agents can use the same engine.

## The pool of configured engines

When you open a workspace, Konen builds the pool from the `engines` object in `config/engines.json`. Each entry defines one engine, and Konen uses its identifier to find it in the pool.

Suppose the pool contains two engines with identifiers `claude_sonnet` and `gpt_luna`. Enter `/engine list` to see their identifiers in the *Engine* column. The other columns show the model family, model name, and names of any configuration fields for each engine.

## Adding and removing engines

Use `/engine add` to add an engine. Konen asks for an engine identifier, model family, model name, and optional configuration as a JSON object. To add `gpt_luna` to another workspace, start Konen with `OPENAI_API_KEY` set and enter the following.

```text
konen> /engine add
Engine UID: gpt_luna
Model family: gpt
Model name: gpt-6-luna
Config JSON (optional; do not put API keys here): {"reasoning_effort": "high"}
```

Konen saves the engine in `config/engines.json` and adds it to the pool for the current session. You can leave the configuration blank to use the default settings.

Before removing an engine, reassign any agents that use it or remove their engine assignments. To remove `gpt_luna`, enter `/engine remove gpt_luna` and confirm.

## Reusing an engine across agents

To reuse an engine, assign it to more than one agent. The agents use the same model and engine settings. On each turn, Konen tells the model which agent is active and what role that agent has.

Suppose `ai_scientist` uses `gpt_luna` and `philosopher` uses `claude_sonnet`. Enter `/mapping assign philosopher gpt_luna` and, when Konen asks for confirmation, type `y` and press Enter. Use `/mapping list` to check that both agents are assigned to `gpt_luna`.
