
# Unified Async LLM Client

**Coderhouse — AI Engineering | Pre-entrega 1**

Cliente unificado y asíncrono para interactuar con modelos de lenguaje de OpenAI y Anthropic utilizando Python 3.12.

## Objetivo

Implementar una interfaz común para diferentes proveedores LLM, incorporando programación asíncrona, streaming, validación de datos y manejo de errores.

## Funcionalidades

- Intercambiabilidad entre OpenAI y Anthropic.
- Generación asíncrona mediante async/await.
- Streaming de texto mediante async for y yield.
- Validación de mensajes y configuración con Pydantic.
- Selección del proveedor mediante variables de entorno.
- Captura de errores de conexión, autenticación y límites de tasa.

## Arquitectura

```text
main.py
   |
   v
AsyncLLMManager
   |
   +---- OpenAIClient
   |
   +---- AnthropicClient
             |
             v
        BaseLLMClient

Métodos comunes:
- generate()
- stream()
```

## Estructura del proyecto

```text
PRE_ENTREGA_01/
├── schemas.py
├── base.py
├── openai_client.py
├── anthropic_client.py
├── manager.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requisitos

- Python 3.12
- Git
- Cuenta de API de OpenAI o Anthropic
- Credenciales y créditos disponibles en el proveedor seleccionado

## Instalación

### 1. Crear el entorno virtual

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
```

### 2. Activar el entorno

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```powershell
python -m pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear el archivo `.env` a partir del ejemplo:

```powershell
Copy-Item .env.example .env
```

Configurar las variables necesarias:

```dotenv
LLM_PROVIDER=anthropic

OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini

ANTHROPIC_API_KEY=
ANTHROPIC_MODEL=claude-haiku-4-5-20251001
```

Agregar las claves reales únicamente al archivo `.env`.

Los identificadores de modelo pueden cambiarse por otros compatibles y disponibles para la cuenta.

## Ejecución

Con el entorno virtual activado:

```powershell
python main.py
```

El programa realiza la pregunta:

**¿Qué es la entropía?**

Primero ejecuta una generación normal y después una generación mediante streaming.

### Salida esperada

```text
=== GENERACIÓN NORMAL ===

La entropía es una magnitud física...

=== STREAMING ===

La entropía es una magnitud...

Programa finalizado.
```

## Cambiar de proveedor

Modificar `LLM_PROVIDER` en el archivo `.env`:

```dotenv
LLM_PROVIDER=openai
```

O:

```dotenv
LLM_PROVIDER=anthropic
```

No es necesario modificar `main.py`.

## Validación con Pydantic

El archivo `schemas.py` contiene:

**ChatMessage**
- role: system, user o assistant.
- content: texto no vacío.

**ModelConfig**
- temperature: entre 0 y 2.
- max_tokens: entero mayor que cero.

Los valores se validan antes de utilizarse.

La temperatura se valida en el esquema, pero no se envía actualmente a los proveedores, para mantener compatibilidad con los modelos seleccionados.

## Manejo de errores

Los clientes capturan las siguientes categorías de errores:

- RateLimitError
- AuthenticationError
- APIConnectionError
- APIError

Estas excepciones se transforman en errores controlados que `main.py` puede gestionar.

Una cuota agotada requiere agregar créditos al proveedor. No se implementan reintentos automáticos en esta versión.

## Seguridad

Las credenciales se almacenan exclusivamente en `.env`.

El archivo `.gitignore` excluye:

- .env
- .venv/
- __pycache__/
- *.pyc

Nunca se deben publicar claves reales en GitHub.

## Tecnologías

- Python 3.12
- Asyncio
- OpenAI Python SDK
- Anthropic Python SDK
- Pydantic
- python-dotenv

## Autor

clopezu-dev

Proyecto académico desarrollado para la primera pre-entrega del curso AI Engineering de Coderhouse.
