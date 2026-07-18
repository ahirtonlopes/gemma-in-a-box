# Changelog

Todas as mudanças notáveis deste projeto são documentadas aqui.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/), e este projeto adere
ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [0.1.0] - 2026-07-18

### Adicionado
- Scaffold inicial: Ollama + API gateway em FastAPI (`/health`, `/chat`), orquestrados via `docker-compose.yml`
- Variante GPU com vLLM (`docker-compose.vllm.yml`)
- `Modelfile` para customização do modelo no Ollama
- Scripts `pull-model.sh` e `smoke-test.sh`
- CI (lint, validação do compose, build da imagem da API)
- Documentação: README com quickstart de 30s, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `ROADMAP.md`, plano de implementação e calendário de conteúdo de 6 meses

### Alterado
- Modelo padrão atualizado de Gemma 3 para **Gemma 4** (`gemma4:e2b`), lançado pelo Google em 2026

### Verificado
- Pipeline ponta a ponta validado localmente: `docker compose up` → `pull-model.sh` → `smoke-test.sh` passam com Gemma 4 rodando 100% em containers (`/health` e `/chat` responderam corretamente)

[0.1.0]: https://github.com/ahirtonlopes/gemma-in-a-box/releases/tag/v0.1.0
