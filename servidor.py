# =============================================================================
#  SERVIDOR DE IA - FastAPI + Ollama / LM Studio
#
#  Instalación:
#      uv sync
#
#  Arrancar:
#      uv run uvicorn servidor:app --reload --port 8000
#
#  Documentación automática: http://localhost:8000/docs
# =============================================================================

import requests
from fastapi import FastAPI, Request

# -----------------------------------------------------------------------------
# CONFIGURACIÓN
# Cambia la URL y el modelo según dónde esté el LLM
# -----------------------------------------------------------------------------

# Ollama en tu propia máquina:
LLM_URL = "http://localhost:11434/v1/chat/completions"
MODELO = "llama3.2"

# LM Studio en la máquina del profe (pon la IP que te dé):
# LLM_URL = "http://192.168.1.50:1234/v1/chat/completions"
# MODELO = "llama-3.2-1b-instruct"


# -----------------------------------------------------------------------------
# INICIAR LA APP
# -----------------------------------------------------------------------------

app = FastAPI()


# =============================================================================
# ENDPOINT 1: Health check
# Sirve para comprobar que el servidor está vivo
# Pruébalo en: GET http://localhost:8000/health
# =============================================================================

@app.get("/health")
def health():
    return {"status": "ok", "mensaje": "El servidor está vivo"}


# =============================================================================
# ENDPOINT 2: Sumar dos números
# El ejemplo más sencillo de lo que es una API REST:
# le mandas dos números y te devuelve la suma
# Pruébalo en: POST http://localhost:8000/sumar
#
# Body de ejemplo:
# {
#     "a": 5,
#     "b": 3
# }
# =============================================================================

@app.post("/sumar")
async def sumar(request: Request):
    datos = await request.json()
    resultado = datos["a"] + datos["b"]
    return {"a": datos["a"], "b": datos["b"], "resultado": resultado}


# =============================================================================
# ENDPOINT 3: Preguntar al LLM
# Recibe una pregunta y devuelve la respuesta del modelo
# Pruébalo en: POST http://localhost:8000/preguntar
#
# Body de ejemplo:
# {
#     "pregunta": "¿Qué es un Script en Roblox?"
# }
# =============================================================================

@app.post("/preguntar")
async def preguntar(request: Request):
    # Leemos el JSON que nos manda el cliente
    datos = await request.json()
    pregunta = datos["pregunta"]

    # Llamamos al LLM y obtenemos la respuesta
    respuesta = llamar_llm(pregunta)

    # Devolvemos la respuesta al cliente
    return {"pregunta": pregunta, "respuesta": respuesta}


# =============================================================================
# FUNCIÓN AUXILIAR: Llamar al LLM
# Esta función hace la llamada real al modelo de IA
# =============================================================================

def llamar_llm(pregunta: str) -> str:
    payload = {
        "model": MODELO,
        "messages": [{"role": "user", "content": pregunta}],
        "stream": False   # False = esperamos la respuesta completa de golpe
    }

    respuesta = requests.post(LLM_URL, json=payload, timeout=60)
    respuesta.raise_for_status()  # Lanza error si algo falla

    return respuesta.json()["choices"][0]["message"]["content"].strip()


# =============================================================================
# Arrancar directamente con: python servidor.py
# =============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("servidor:app", host="0.0.0.0", port=8000, reload=True)
