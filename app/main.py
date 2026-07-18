"""API gateway simples para servir o Gemma via Ollama.

Endpoints:
  GET  /health -> status do serviço e do modelo
  POST /chat   -> {"prompt": "..."} -> resposta gerada pelo modelo
"""
import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL_NAME = os.getenv("MODEL_NAME", "gemma3:1b")

app = FastAPI(title="gemma-in-a-box", version="0.1.0")


class ChatRequest(BaseModel):
    prompt: str
    stream: bool = False


@app.get("/health")
async def health():
    """Confirma que a API está de pé e reporta o modelo configurado."""
    return {"status": "ok", "model": MODEL_NAME, "ollama": OLLAMA_URL}


@app.post("/chat")
async def chat(req: ChatRequest):
    """Encaminha o prompt ao Ollama e devolve a resposta do modelo."""
    payload = {"model": MODEL_NAME, "prompt": req.prompt, "stream": False}
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            r = await client.post(f"{OLLAMA_URL}/api/generate", json=payload)
            r.raise_for_status()
            data = r.json()
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"Erro ao falar com o Ollama: {e}")
    return {"model": MODEL_NAME, "response": data.get("response", "").strip()}
