# LLM engines

An LLM engine sends requests to a model provider and returns the model's responses to Konen. Each engine has a model family, a model name, and optional configuration. On each turn, Konen uses the engine assigned to the active agent.

## Model family, model name, and configuration

The `model_family` field tells Konen which provider to contact. Konen supports `claude`, `gemini`, `gpt`, `kimi`, and `qwen`. The `model_name` field identifies the model to request from that provider. The optional `config` object holds settings that depend on the provider and model.

Konen reads these fields from the `engines` object in `config/engines.json`. Suppose it contains the following entry for an engine with the identifier `gpt_luna`.

```json
{
  "gpt_luna": {
    "model_family": "gpt",
    "model_name": "gpt-6-luna",
    "config": {
      "reasoning_effort": "high"
    }
  }
}
```

This engine requests a response from OpenAI's `gpt-6-luna` with `reasoning_effort` set to `high`. At the Konen prompt, enter `/engine show gpt_luna` to see the engine's model family, model name, and configuration.

Use `config.base_url` to override the base URL for any engine. If you omit it, the engine uses its environment setting or default URL. For Qwen, set `QWEN_BASE_URL` if you omit `config.base_url`.

## Provider credentials

Set the API keys for the engines in your workspace in the shell where you start Konen. This keeps the keys out of `config/engines.json`. For the `gpt_luna` engine above, set `OPENAI_API_KEY`.

| Model family | Environment variable |
| --- | --- |
| `claude` | `ANTHROPIC_API_KEY` |
| `gemini` | `GEMINI_API_KEY` or `GOOGLE_API_KEY`. If both are set, `GOOGLE_API_KEY` takes precedence. |
| `gpt` | `OPENAI_API_KEY` |
| `kimi` | `KIMI_API_KEY` |
| `qwen` | `QWEN_API_KEY` |

## Engine responses

When an engine returns text, Konen displays it as the agent's response. Konen keeps the response text and metadata in the session's transcript history. The metadata includes the engine identifier, model family, and model name. The metadata can also include details reported by the provider, such as a response identifier, a response status, or token counts.

Use `/turn 1 metadata` to see the first turn with its metadata. If that turn used `gpt_luna`, the metadata shows `gpt_luna` as the engine identifier and `gpt-6-luna` as the model name.

An engine can also return provider continuation state, such as a response identifier. Konen keeps this state during the session and can use it in later requests to continue an exchange.
