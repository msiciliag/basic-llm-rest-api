# =============================================================================
#  CLIENTE - Cómo hablar con nuestra API
#
#  Uso: uv run python cliente.py
# =============================================================================

import requests
import json

# La URL de nuestro servidor FastAPI
API_URL = "http://localhost:8000"


# =============================================================================
# EJEMPLO 1: Health check
# Comprobamos que el servidor está vivo
# =============================================================================

print("=== 1. HEALTH CHECK ===")

respuesta = requests.get(f"{API_URL}/health")

print(f"Status: {respuesta.status_code}")   # 200 = todo bien
print(f"Respuesta: {respuesta.json()}")


# =============================================================================
# EJEMPLO 2: Sumar dos números
# El ejemplo más sencillo: le mandamos dos números y el servidor los suma
# =============================================================================

print("\n=== 2. SUMAR DOS NÚMEROS ===")

body = {"a": 5, "b": 3}

respuesta = requests.post(f"{API_URL}/sumar", json=body)

print(f"Enviamos: {body}")
print(f"Respuesta: {respuesta.json()}")


# =============================================================================
# EJEMPLO 3: Hacer una pregunta al LLM
# =============================================================================

print("\n=== 3. PREGUNTA AL LLM ===")

body = {
    "pregunta": "¿Qué es un Script en Roblox? Responde en 2 frases."
}

print(f"Preguntando: {body['pregunta']}")

respuesta = requests.post(f"{API_URL}/preguntar", json=body)

datos = respuesta.json()
print(f"\nRespuesta:\n{datos['respuesta']}")


# =============================================================================
# EJEMPLO 4: Ver el JSON completo que devuelve el servidor
# Útil para entender la estructura
# =============================================================================

print("\n=== 4. JSON COMPLETO ===")

body = {"pregunta": "¿Qué es Lua en una frase?"}
respuesta = requests.post(f"{API_URL}/preguntar", json=body)

print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))


# =============================================================================
# EXTRA: Llamar a Ollama directamente (sin pasar por FastAPI)
# Para entender cómo funciona por dentro
# =============================================================================

print("\n=== EXTRA: LLAMADA DIRECTA A OLLAMA ===")

OLLAMA_URL = "http://localhost:11434/api/generate"

payload = {
    "model": "llama3.2",
    "prompt": "¿Qué es un RemoteEvent en Roblox? Una frase.",
    "stream": False
}

try:
    respuesta = requests.post(OLLAMA_URL, json=payload, timeout=60)
    respuesta.raise_for_status()

    datos = respuesta.json()
    print(f"Respuesta: {datos['response']}")

except requests.exceptions.ConnectionError:
    print("No se puede conectar a Ollama. ¿Está arrancado?")
    print("Prueba: ollama serve")
