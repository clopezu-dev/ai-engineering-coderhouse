import anthropic
from collections.abc import AsyncIterator

from anthropic import AsyncAnthropic

from base import BaseLLMClient
from schemas import ChatMessage, ModelConfig


class AnthropicClient(BaseLLMClient):
    """Cliente asíncrono para modelos de Anthropic."""

    def __init__(self, api_key: str, model: str):
        self.client = AsyncAnthropic(api_key=api_key)
        self.model = model

    def _prepare_messages(
        self,
        messages: list[ChatMessage]
    ) -> tuple[list[dict], str]:

        system = "\n".join(
            m.content for m in messages
            if m.role == "system"
        )

        conversation = [
            m.model_dump()
            for m in messages
            if m.role != "system"
        ]

        return conversation, system

   
    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig
    ) -> str:

        conversation, system = self._prepare_messages(messages)

        kwargs = {
            "model": self.model,
            "messages": conversation,
            "max_tokens": config.max_tokens
        }

        if system:
            kwargs["system"] = system

        try:
            response = await self.client.messages.create(**kwargs)

            return "".join(
                block.text
                for block in response.content
                if block.type == "text"
            )

        except anthropic.RateLimitError as error:
            raise RuntimeError(
                "Anthropic: límite de solicitudes o cuota."
            ) from error

        except anthropic.AuthenticationError as error:
            raise RuntimeError(
                "Anthropic: API key inválida."
            ) from error

        except anthropic.APIConnectionError as error:
            raise RuntimeError(
                "Anthropic: problema de conexión."
            ) from error

        except anthropic.APIError as error:
            raise RuntimeError(
                "Anthropic: error del proveedor."
            ) from error



    async def stream(
        self,
        messages: list[ChatMessage],
        config: ModelConfig
    ) -> AsyncIterator[str]:

        conversation, system = self._prepare_messages(messages)

        kwargs = {
            "model": self.model,
            "messages": conversation,
            "max_tokens": config.max_tokens
        }

        if system:
            kwargs["system"] = system

        try:
            async with self.client.messages.stream(
                **kwargs
            ) as response:

                async for token in response.text_stream:
                    yield token

        except anthropic.RateLimitError as error:
            raise RuntimeError(
                "Anthropic: límite de solicitudes o cuota."
            ) from error

        except anthropic.AuthenticationError as error:
            raise RuntimeError(
                "Anthropic: API key inválida."
            ) from error

        except anthropic.APIConnectionError as error:
            raise RuntimeError(
                "Anthropic: problema de conexión."
            ) from error

        except anthropic.APIError as error:
            raise RuntimeError(
                "Anthropic: error del proveedor."
            ) from error


        if system:
            kwargs["system"] = system

        async with self.client.messages.stream(**kwargs) as response:
            async for token in response.text_stream:
                yield token
