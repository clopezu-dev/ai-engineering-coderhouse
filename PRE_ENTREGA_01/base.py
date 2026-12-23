
from abc import ABC, abstractmethod
from collections.abc import AsyncIterator

from schemas import ChatMessage, ModelConfig


class BaseLLMClient(ABC):
    """Contrato común para todos los proveedores de LLM."""

    @abstractmethod
    async def generate(
        self,
        messages: list[ChatMessage],
        config: ModelConfig
    ) -> str:
        """Devuelve la respuesta completa del modelo."""
        pass

    @abstractmethod
    async def stream(
        self,
        messages: list[ChatMessage],
        config: ModelConfig
    ) -> AsyncIterator[str]:
        """Entrega fragmentos de texto progresivamente."""
        pass
