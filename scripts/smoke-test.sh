#!/usr/bin/env bash
# Verifica se a API responde e se o modelo gera texto.
set -euo pipefail
PORT="${API_PORT:-8000}"
echo "🔎 /health"
curl -fsS "localhost:${PORT}/health" && echo
echo "🔎 /chat"
curl -fsS "localhost:${PORT}/chat" -H 'content-type: application/json' \
  -d '{"prompt":"Diga ola em uma palavra."}'
echo
echo "✅ Smoke test concluido."
