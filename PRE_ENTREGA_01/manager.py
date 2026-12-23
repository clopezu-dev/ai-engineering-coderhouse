
import os

from dotenv import load_dotenv

from base import BaseLLMClient
from openai_client import OpenAIClient
from anthropic_client import AnthropicClient


class AsyncLLMManager:
    """Selecciona el proveedor configurado en .env."""

    @staticmethod
    def create_client() -> BaseLLMClient:
        load_dotenv()

        provider = os.getenv(
            "LLM_PROVIDER", "openai"
        ).strip().lower()

        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY")
            model = os.getenv(
                "OPENAI_MODEL", "gpt-4o-mini"
            )

            if not api_key:
                raise ValueError(
                    "Falta OPENAI_API_KEY en .env"
                )

            return OpenAIClient(api_key, model)

        if provider == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            model = os.getenv(
                "ANTHROPIC_MODEL",
                "claude-haiku-4-5-20251001"
            )

            if not api_key:
                raise ValueError(
                    "Falta ANTHROPIC_API_KEY en .env"
                )

            return AnthropicClient(api_key, model)

        raise ValueError(
            f"Proveedor no soportado: {provider}"
        )
