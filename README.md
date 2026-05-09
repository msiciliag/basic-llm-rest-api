# Taller de IA - API con FastAPI y Ollama

Un servidor REST sencillo que conecta con un modelo de IA local.

## Instalación

Instala [uv](https://docs.astral.sh/uv/getting-started/installation/) si no lo tienes:

```bash
# Mac / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Luego instala las dependencias del proyecto:

```bash
uv sync
```

## Arrancar el servidor

```bash
uv run uvicorn servidor:app --reload --port 8000
```

Luego abre **http://localhost:8000/docs** para ver y probar los endpoints.

## Ejecutar el cliente

```bash
uv run python cliente.py
```

---

## Endpoints

| Método | Ruta | Qué hace |
|--------|------|----------|
| POST | `/sumar` | Suma dos números (ejemplo básico de API REST) |
| GET | `/health` | Comprueba que el servidor vive |
| POST | `/preguntar` | Envía una pregunta al LLM |

### Ejemplo de petición a `/preguntar`

```json
{
    "pregunta": "¿Qué es un Script en Roblox?"
}
```

### Ejemplo de respuesta

```json
{
    "pregunta": "¿Qué es un Script en Roblox?",
    "respuesta": "Un Script en Roblox es..."
}
```

---

## Configuración

En `servidor.py`, cambia la URL según dónde esté el modelo:

```python
# Ollama en tu propia máquina:
LLM_URL = "http://localhost:11434/api/generate"

# LM Studio en la máquina del profe (pon la IP que te dé):
# LLM_URL = "http://192.168.1.50:11434/api/generate"
```

También puedes cambiar el modelo:

```python
MODELO = "llama3.2"  # o el que tengas descargado
```
