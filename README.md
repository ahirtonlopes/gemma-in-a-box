# 🐳 gemma-in-a-box

> Sirva o **Gemma** (e outros LLMs) em containers reprodutíveis — do zero ao primeiro token com um único `docker compose up`.

Um projeto open source didático que empacota um modelo de linguagem + uma API de inferência em containers, mostrando na prática como conteinerizar LLMs para uso local, em agentes e em produção. Feito para ser clonado, rodado e estudado.

[![CI](https://github.com/AhirtonLopes/gemma-in-a-box/actions/workflows/ci.yml/badge.svg)](https://github.com/AhirtonLopes/gemma-in-a-box/actions)
![License](https://img.shields.io/badge/license-MIT-blue)
![Docker](https://img.shields.io/badge/docker-compose-2496ED?logo=docker&logoColor=white)

---

## ⚡ Quickstart (30 segundos)

```bash
git clone https://github.com/AhirtonLopes/gemma-in-a-box.git
cd gemma-in-a-box
cp .env.example .env
docker compose up -d          # sobe o Ollama + a API
./scripts/pull-model.sh       # baixa o Gemma para dentro do container
curl -s localhost:8000/health # deve responder {"status":"ok"}
```

Depois, mande seu primeiro prompt:

```bash
curl -s localhost:8000/chat -H 'content-type: application/json' \
  -d '{"prompt":"Explique containers para IA em uma frase."}' | jq
```

---

## 🧭 O que tem aqui

| Componente | Papel |
|---|---|
| **Ollama** (container) | Runtime que serve o modelo Gemma localmente |
| **API Gateway** (FastAPI, container) | Expõe `/chat` e `/health`, pronta para agentes/apps |
| **docker-compose.yml** | Sobe tudo com um comando (perfil padrão: Ollama) |
| **docker-compose.vllm.yml** | Variante com vLLM + GPU para inferência de alta vazão |
| **Modelfile** | Customização do modelo (system prompt, parâmetros) |

## 🗺️ Roadmap

Veja [`docs/ROADMAP.md`](docs/ROADMAP.md). Este repositório é o projeto flagship de uma jornada de conteúdo sobre **Docker para LLMs e agentes** — cada release vira um artigo + um vídeo (ver [`docs/content-plan.md`](docs/content-plan.md)).

## 🤝 Contribuindo

Contribuições são muito bem-vindas! Comece por uma issue marcada como `good first issue` e leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 Licença

MIT © Ahirton Lopes — veja [LICENSE](LICENSE).
