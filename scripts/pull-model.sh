#!/usr/bin/env bash
# Baixa o modelo definido em .env para dentro do container do Ollama.
set -euo pipefail
MODEL="${MODEL_NAME:-$(grep -E '^MODEL_NAME=' .env 2>/dev/null | cut -d= -f2)}"
MODEL="${MODEL:-gemma3:1b}"
echo "⬇️  Baixando modelo: ${MODEL}"
docker compose exec ollama ollama pull "${MODEL}"
echo "✅ Modelo ${MODEL} pronto."
