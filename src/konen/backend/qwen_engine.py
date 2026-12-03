import copy
import os
from dataclasses import dataclass
from typing import Any

from openai import OpenAI

from .llm_engine import LLMEngine
from .llm_response import LLMResponse


@dataclass(slots=True)
class QwenEngine(LLMEngine):
    """Qwen execution engine for OpenAI-compatible endpoints."""

    def __post_init__(self) -> None:
        if self.model_family != "qwen":
            raise ValueError("QwenEngine requires model_family='qwen'.")
        super().__post_init__()

    def _initialize_client(self) -> OpenAI:
        """Initialize the Qwen client from configuration or environment."""
        base_url = self.config.get("base_url")
        if base_url is None:
            base_url = os.getenv("QWEN_BASE_URL")
        if not isinstance(base_url, str) or not base_url.strip():
            raise ValueError(
                "Set QWEN_BASE_URL or provide QwenEngine.config['base_url']."
            )

        api_key = self.config.get("api_key")
        if api_key is None:
            api_key = os.getenv("QWEN_API_KEY")
        if not isinstance(api_key, str) or not api_key.strip():
            raise ValueError(
                "Set QWEN_API_KEY or provide QwenEngine.config['api_key']."
            )

        return OpenAI(base_url=base_url, api_key=api_key)

    def prepare_provider_state(
        self, states: list[dict[str, Any]]
    ) -> dict[str, Any] | None:
        """Prepare Qwen message history from prior provider states."""
        if not states:
            return None

        messages: list[dict[str, Any]] = []
        for state in states:
            for key, role in (
                ("user_message", "user"),
                ("assistant_message", "assistant"),
            ):
                message = state.get(key)
                if not isinstance(message, dict) or message.get("role") != role:
                    raise ValueError(
                        f"Qwen provider state must contain '{key}' with role '{role}'."
                    )
                messages.append(message)

        return {"messages": copy.deepcopy(messages)}

    def generate_response(
        self,
        prompt: str,
        system_instruction: str | None = None,
        provider_state: dict[str, Any] | None = None,
    ) -> LLMResponse:
        """Generate a response with the Chat Completions API."""
        messages = self._previous_messages(provider_state)
        if system_instruction is not None:
            messages.insert(0, {"role": "system", "content": system_instruction})
        user_message = {"role": "user", "content": prompt}
        messages.append(user_message)

        completion = self.client.chat.completions.create(
            model=self.model_name, messages=messages, **self._request_options()
        )
        if not completion.choices:
            raise RuntimeError("Qwen response did not return a completion choice.")

        choice = completion.choices[0]
        message = choice.message
        if message.tool_calls or message.function_call:
            raise RuntimeError(
                "Qwen returned tool calls, but Konen tool continuation is not "
                "implemented."
            )

        metadata = self._build_response_metadata()
        metadata["provider_response_id"] = completion.id
        metadata["finish_reason"] = choice.finish_reason

        usage = completion.usage
        if usage is not None:
            token_usage = {
                "input_token_count": usage.prompt_tokens,
                "output_token_count": usage.completion_tokens,
                "total_token_count": usage.total_tokens,
            }
            output_details = usage.completion_tokens_details
            if (
                output_details is not None
                and output_details.reasoning_tokens is not None
            ):
                token_usage["reasoning_token_count"] = output_details.reasoning_tokens
            metadata["token_usage"] = token_usage

        text = message.content or message.refusal or None
        assistant_message = {"role": "assistant", "content": text or ""}
        # Qwen servers can return either field name for the reasoning trace.
        reasoning_content = getattr(message, "reasoning_content", None)
        if reasoning_content is None:
            reasoning_content = getattr(message, "reasoning", None)
        if isinstance(reasoning_content, str):
            assistant_message["reasoning_content"] = reasoning_content

        return LLMResponse(
            text=text,
            metadata=metadata,
            provider_state={
                "user_message": user_message,
                "assistant_message": assistant_message,
            },
        )

    def _request_options(self) -> dict[str, Any]:
        """Return the configured Qwen request options."""
        options: dict[str, Any] = {}
        extra_body: dict[str, Any] = {}

        reasoning_effort = self.config.get("reasoning_effort")
        if reasoning_effort is not None:
            if not isinstance(reasoning_effort, str) or not reasoning_effort.strip():
                raise ValueError(
                    "QwenEngine.config['reasoning_effort'] must be a non-empty string."
                )
            options["reasoning_effort"] = reasoning_effort

        chat_template_kwargs = self.config.get("chat_template_kwargs")
        if chat_template_kwargs is not None:
            if not isinstance(chat_template_kwargs, dict):
                raise ValueError(
                    "QwenEngine.config['chat_template_kwargs'] must be a dictionary."
                )
            extra_body["chat_template_kwargs"] = copy.deepcopy(chat_template_kwargs)

        thinking_token_budget = self.config.get("thinking_token_budget")
        if thinking_token_budget is not None:
            if (
                not isinstance(thinking_token_budget, int)
                or isinstance(thinking_token_budget, bool)
                or thinking_token_budget < 0
            ):
                raise ValueError(
                    "QwenEngine.config['thinking_token_budget'] must be a "
                    "non-negative integer."
                )
            extra_body["thinking_token_budget"] = thinking_token_budget

        if extra_body:
            options["extra_body"] = extra_body

        return options

    @staticmethod
    def _previous_messages(
        provider_state: dict[str, Any] | None,
    ) -> list[dict[str, Any]]:
        """Validate and return prior Qwen messages."""
        if provider_state is None:
            return []

        messages = provider_state.get("messages")
        if not isinstance(messages, list) or not messages:
            raise ValueError(
                "Qwen prepared provider state must contain a non-empty 'messages' list."
            )

        for message in messages:
            if not isinstance(message, dict) or message.get("role") not in (
                "user",
                "assistant",
            ):
                raise ValueError(
                    "Qwen provider state messages must have role 'user' or 'assistant'."
                )
            if not isinstance(message.get("content"), str):
                raise ValueError("Qwen provider state messages must contain text.")

        return copy.deepcopy(messages)
