import logging
import os

from src.llm_providers.base import BaseLLMProvider

logger = logging.getLogger(__name__)


class OpenAIProvider(BaseLLMProvider):
    def __init__(self):
        import openai
        self._client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self._model = os.getenv("OPENAI_MODEL", "gpt-4o")

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        response = self._client.chat.completions.create(
            model=self._model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=2048,
        )
        return response.choices[0].message.content


class AzureOpenAIProvider(BaseLLMProvider):
    """Azure OpenAI provider authenticated via API key."""

    def __init__(self):
        from openai import AzureOpenAI

        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview")
        self._deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

        if not endpoint or not api_key or not self._deployment:
            raise ValueError(
                "AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, and AZURE_OPENAI_DEPLOYMENT_NAME must be set."
            )

        self._client = AzureOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version=api_version,
        )

    def complete(self, system_prompt: str, user_prompt: str) -> str:
        # gpt-5 / o-series models do not support the 'system' role.
        # Fold the system instructions into the user message instead.
        merged_user = f"{system_prompt}\n\n{user_prompt}"

        response = self._client.chat.completions.create(
            model=self._deployment,
            messages=[{"role": "user", "content": merged_user}],
            max_completion_tokens=16384,
        )

        choice = response.choices[0]
        content = choice.message.content
        refusal = getattr(choice.message, "refusal", None)

        logger.info(
            "finish_reason=%s | content_len=%s | refusal=%s | raw_message=%s",
            choice.finish_reason,
            len(content) if content is not None else "None",
            refusal,
            choice.message,
        )

        # Treat both None and empty string as no content
        if not content:
            return f"[No content returned. finish_reason={choice.finish_reason}, refusal={refusal}]"

        return content
