.PHONY: up down logs pull test fmt

up:            ## Sobe os containers (Ollama + API)
	docker compose up -d

down:          ## Derruba os containers
	docker compose down

logs:          ## Acompanha os logs
	docker compose logs -f

pull:          ## Baixa o modelo definido em .env
	./scripts/pull-model.sh

test:          ## Roda o smoke test da API
	./scripts/smoke-test.sh

fmt:           ## Formata o código Python
	ruff check --fix app/ || true
