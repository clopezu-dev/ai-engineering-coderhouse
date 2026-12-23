
import asyncio

from manager import AsyncLLMManager
from schemas import ChatMessage, ModelConfig


async def main():
    """Ejecuta una consulta normal y otra en streaming."""

    try:
        # 1. Seleccionar proveedor
        client = AsyncLLMManager.create_client()

        # 2. Preparar el mensaje
        messages = [
            ChatMessage(
                role="user",
                content="¿Qué es la entropía?"
            )
        ]

        # 3. Configurar parámetros
        config = ModelConfig(
            max_tokens=300
        )

        # 4. Generación normal
        print("\n=== GENERACIÓN NORMAL ===")

        response = await client.generate(
            messages, config
        )

        print(response)

        # 5. Generación streaming
        print("\n=== STREAMING ===")

        async for token in client.stream(
            messages, config
        ):
            print(token, end="", flush=True)

        print("\n\nPrograma finalizado.")

    
    except ValueError as error:
        print(f"Error de configuración: {error}")

    except RuntimeError as error:
        print(f"Error controlado: {error}")


if __name__ == "__main__":
    asyncio.run(main())

