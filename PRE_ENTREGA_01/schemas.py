
from typing import Literal
from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    """Representa un mensaje enviado al LLM."""

    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)


class ModelConfig(BaseModel):
    """Configuración para generar respuestas."""

    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=300, gt=0)
