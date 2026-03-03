import os
from dotenv import load_dotenv
from src.llm_providers.base import BaseLLMProvider

load_dotenv()

_PROVIDERS = {
    "anthropic": "src.llm_providers.anthropic.AnthropicProvider",
    "openai": "src.llm_providers.openai.OpenAIProvider",
    "azure-openai": "src.llm_providers.openai.AzureOpenAIProvider",
}


def get_provider() -> BaseLLMProvider:
    """Instantiate and return the provider selected by the PROVIDER env var."""
    name = os.getenv("PROVIDER", "anthropic").lower()
    if name not in _PROVIDERS:
        supported = ", ".join(f"'{k}'" for k in _PROVIDERS)
        raise ValueError(f"Unknown PROVIDER '{name}'. Supported: {supported}.")

    if name == "anthropic":
        from src.llm_providers.anthropic import AnthropicProvider
        return AnthropicProvider()

    if name == "openai":
        from src.llm_providers.openai import OpenAIProvider
        return OpenAIProvider()

    if name == "azure-openai":
        from src.llm_providers.openai import AzureOpenAIProvider
        return AzureOpenAIProvider()
