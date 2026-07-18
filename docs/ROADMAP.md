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
