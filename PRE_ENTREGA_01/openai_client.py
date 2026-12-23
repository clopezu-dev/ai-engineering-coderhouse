
import openai
from collections.abc import AsyncIterator

from openai import AsyncOpenAI

from base import BaseLLMClient
from schemas import ChatMessage, ModelConfig


class OpenAIClient(BaseLLMClient):
    """Cliente asíncrono para modelos de OpenAI."""

    def __init__(self, api_key: str, model: str):
        self.client = AsyncOpenAI(api_key=api_key)
        self.model = model

    
    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig
    ) -> str:

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[m.model_dump() for m in messages],
                max_completion_tokens=config.max_tokens
            )

            return response.choices[0].message.content or ""

        except openai.RateLimitError as error:
            raise RuntimeError(
                "OpenAI: límite de solicitudes o cuota agotada."
            ) from error

        except openai.AuthenticationError as error:
            raise RuntimeError(
                "OpenAI: API key inválida."
            ) from error

        except openai.APIConnectionError as error:
            raise RuntimeError(
                "OpenAI: problema de conexión."
            ) from error

        except openai.APIError as error:
            raise RuntimeError(
                "OpenAI: error del proveedor."
            ) from error

    
    async def stream(
        self,
        messages: list[ChatMessage],
        config: ModelConfig
    ) -> AsyncIterator[str]:

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[m.model_dump() for m in messages],
                max_completion_tokens=config.max_tokens,
                stream=True
            )

            async for chunk in response:
                if chunk.choices:
                    token = chunk.choices[0].delta.content

                    if token:
                        yield token

        except openai.RateLimitError as error:
            raise RuntimeError(
                "OpenAI: límite de solicitudes o cuota agotada."
            ) from error

        except openai.AuthenticationError as error:
            raise RuntimeError(
                "OpenAI: API key inválida."
            ) from error

        except openai.APIConnectionError as error:
            raise RuntimeError(
                "OpenAI: problema de conexión."
            ) from error

        except openai.APIError as error:
            raise RuntimeError(
                "OpenAI: error del proveedor."
            ) from error

