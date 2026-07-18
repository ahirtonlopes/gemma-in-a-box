# Roadmap

## v0.1 — Fundação (atual)
- [x] Estrutura do repositório (compose, API, CI, docs)
- [x] Servir Gemma via Ollama + API gateway (`/health`, `/chat`)
- [ ] Rodar o smoke test ponta a ponta localmente
- [ ] Primeiro release + artigo/vídeo de lançamento

## v0.2 — Modelos e opções
- [ ] Suporte a múltiplos modelos via variável de ambiente
- [ ] Modo streaming no `/chat`
- [ ] Perfil vLLM (GPU) documentado e testado

## v0.3 — Pronto para agentes
- [ ] Endpoint compatível com OpenAI (`/v1/chat/completions`)
- [ ] Exemplo de agente (Google ADK) consumindo a API
- [ ] Empacotar como servidor MCP

## v0.4 — Comunidade
- [ ] Bateria de `good first issues`
- [ ] Dev Container para contribuir sem instalar nada
- [ ] Benchmark de tamanho de imagem (multi-stage vs. ingênuo)

## v0.5 — Docker Model Runner (proposta, ver `docs/IMPLEMENTATION_PLAN.md`)
- [ ] Perfil de compose novo servindo Gemma 4 via Docker Model Runner (GA em 2026, backend llama.cpp, aceleração Vulkan)
- [ ] Comparativo documentado dos 3 caminhos de serving (Ollama / vLLM / Model Runner)
- [ ] Feedback público sobre o produto — item do checklist de candidatura a Docker Captain
