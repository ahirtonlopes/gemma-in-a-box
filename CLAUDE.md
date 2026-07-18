# CLAUDE.md — gemma-in-a-box

Contexto para o Claude Code ao trabalhar neste repositório.

## Quem
Ahirton Lopes, Ph.D. — Data & AI Senior Manager, 6x Microsoft MVP, 3x Google Developer Expert,
LinkedIn Top Voice, membro do Google Developers Advisory Board. Forte em Gemma, Gemini, RAG,
Google ADK, Keras/JAX.

## Objetivo maior
Este é o projeto open source **flagship** de uma jornada de 6 meses rumo a **Docker Captain** e
**GitHub Star**. Estratégia: conteinerizar a expertise em LLMs/agentes e transformar cada release
em conteúdo (1 artigo + 1 vídeo). Detalhes em `docs/PROJECT_CONTEXT.md`, `docs/ROADMAP.md` e
`docs/content-plan.md`. O "como" e "em que ordem" tático está em
`docs/IMPLEMENTATION_PLAN.md` — inclui o estado verificado do projeto, bloqueadores e decisões
técnicas pendentes; consultar antes de começar qualquer versão nova.

## O que é o projeto
Servir o Gemma (e outros LLMs) em containers reprodutíveis. Componentes:
- `docker-compose.yml` — Ollama (runtime do modelo) + API gateway (FastAPI).
- `app/main.py` — API com `/health` e `/chat` que encaminha para o Ollama (`/api/generate`).
- `docker-compose.vllm.yml` — variante GPU com vLLM.
- `models/Modelfile` — customização do modelo no Ollama.

## Como rodar
```bash
cp .env.example .env
docker compose up -d
./scripts/pull-model.sh
./scripts/smoke-test.sh
```

## Convenções
- Python 3.12; formatação com ruff/black; imports organizados.
- Commits convencionais: feat:, fix:, docs:, chore:, test:.
- Mantenha imagens enxutas (multi-stage) e o README com quickstart de 30s sempre válido.
- Toda nova feature relevante deve virar um item de conteúdo em `docs/content-plan.md`.

## Próximos passos (v0.2)
- Modo streaming no `/chat`.
- Endpoint compatível com OpenAI (`/v1/chat/completions`) para uso em agentes.
- Perfil vLLM testado e documentado.

## Diretrizes ao me ajudar
- Priorize soluções reprodutíveis e didáticas (este repo ensina em público).
- Ao adicionar dependências, justifique e mantenha o build leve.
- Sugira `good first issues` quando fizer sentido, para atrair contribuidores.
