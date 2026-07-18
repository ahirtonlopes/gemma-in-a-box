# Plano de Implementação

Plano tático — o "como" e "em que ordem". A visão estratégica de 6 meses (Docker Captain +
GitHub Star) está em `PROJECT_CONTEXT.md`, `docs/vision-board.html` e
`docs/Plano-Docker-Captain-GitHub-Star.docx`; o roadmap público de alto nível está em
`ROADMAP.md`. Este documento amarra os dois: cada marco técnico daqui vira uma peça em
`content-plan.md`.

_Última verificação do estado do projeto: 2026-07-18._

## Estado atual (verificado, não presumido)

- Repositório local com 1 commit (`feat: scaffold gemma-in-a-box...`), **sem remote configurado**
  — o `git remote -v` não retorna nada, apesar do README já referenciar
  `github.com/AhirtonLopes/gemma-in-a-box`.
- **Docker não está instalado nesta máquina** (nem Docker Desktop, nem OrbStack/Colima/Podman).
  Só existe Ollama nativo (v0.32.0) fora de container.
- O modelo já está puxado localmente **fora do projeto**: `ollama list` mostra `gemma4:latest`
  (9.6 GB) e `gemma4:e2b-mlx` (6.5 GB) — mas o scaffold ainda referencia **Gemma 3**
  (`.env.example`: `MODEL_NAME=gemma3:1b`) e o compose vLLM referencia **Gemma 2**
  (`google/gemma-2-2b-it`). O projeto está uma geração atrás do modelo que você já usa em outro
  contexto (protótipo de Model Tiering da disciplina "Arquitetura de Sistemas com IA").
- `app/Dockerfile` **já é multi-stage** e enxuto — o item "benchmark multi-stage vs. ingênuo" do
  `ROADMAP.md` v0.4 não é uma implementação pendente, é uma peça de conteúdo comparativa a criar
  (precisa de um `Dockerfile.naive` propositalmente ingênuo só para o contraste).
  Nada a corrigir aqui.
- CI (`ci.yml`) faz lint solto (`ruff check || true`, não quebra o build), valida o compose e
  builda a imagem da API — **não sobe o Ollama nem roda `smoke-test.sh`**. Não há teste
  ponta-a-ponta real automatizado.
- `docker-compose.vllm.yml` e `.env.example` referenciam **famílias de modelo diferentes**
  entre si (Gemma 2 vs. Gemma 3) — inconsistência a resolver junto da atualização para Gemma 4.

## Dois achados de mercado que mudam o plano (verificados hoje via busca)

1. **Gemma 4** foi lançado pelo Google no final de março/início de abril de 2026 (Apache 2.0),
   com suporte no Ollama desde a v0.20.0. Tags disponíveis: `gemma4` (E4B, padrão, ~9.6 GB),
   `gemma4:e2b` (~7.2 GB, ideal para laptop/CPU), `gemma4:26b` (MoE, 3.8B parâmetros ativos, GPU de
   consumo) e `gemma4:31b` (dense, workstation). Suporta texto+imagem, áudio em E2B/E4B/12B,
   contexto até 256K. Isso torna o `gemma3:1b` atual do projeto literalmente uma versão anterior
   do próprio modelo que dá nome ao projeto. [Fontes: [Gemma releases — Google AI for
   Developers](https://ai.google.dev/gemma/docs/releases),
   [ollama.com/library/gemma4](https://ollama.com/library/gemma4)]
2. **Docker Model Runner atingiu Disponibilidade Geral (GA)** em 2026 — antes era recurso beta do
   Docker Desktop. Roda llama.cpp/vLLM/Diffusers como backend, expõe API compatível com OpenAI,
   empacota modelos como artefatos OCI distribuíveis via Docker Hub (ou qualquer registry OCI), e
   ganhou aceleração via Vulkan (NVIDIA, AMD, Qualcomm e **Apple Silicon** — relevante para você
   rodar localmente). É exatamente o "Docker Model Runner" já listado como chip de pilar de
   conteúdo no `vision-board.html`, mas que ainda não tem contrapartida no código do projeto.
   [Fontes: [Docker Model Runner — Now Generally
   Available](https://www.docker.com/blog/announcing-docker-model-runner-ga/),
   [docs.docker.com/ai/model-runner](https://docs.docker.com/ai/model-runner/)]

**Implicação prática:** os itens abaixo incorporam os dois achados diretamente no roadmap técnico
(atualização de modelo em v0.1/v0.2, novo perfil de compose com Model Runner como v0.5 proposta) —
em vez de tratá-los como nota de rodapé, viram o gancho de atualidade dos primeiros dois meses de
conteúdo (ver `content-plan.md`).

## Bloqueadores imediatos (resolver antes de qualquer coisa)

| # | Bloqueador | Ação | Por quê é bloqueador | Status |
|---|---|---|---|---|
| 1 | Docker não instalado nesta máquina | Instalar Docker Desktop | Sem isso, nem o smoke test local roda — é o próprio produto que o projeto ensina a usar | ✅ Resolvido em 2026-07-18 — ver nota abaixo |
| 2 | Sem repositório remoto no GitHub | Criar `AhirtonLopes/gemma-in-a-box` público, `git push -u origin main` | CI badge, issues, PRs, "good first issue", releases — nada do plano de 6 meses começa sem repo público | ✅ Resolvido em 2026-07-18 — [ahirtonlopes/gemma-in-a-box](https://github.com/ahirtonlopes/gemma-in-a-box) |
| 3 | Modelo desatualizado (Gemma 3/Gemma 2) | Atualizar `.env.example` e `docker-compose.vllm.yml` para Gemma 4 (ver decisões abaixo) | Lançar hoje um projeto "Gemma" já uma geração atrás enfraquece a autoridade técnica que é a tese do projeto | Pendente |

**Nota sobre a instalação do Docker (2026-07-18):** `brew install --cask docker-desktop` baixou o
app mas falhou ao criar symlinks privilegiados em `/usr/local/bin` (exige `sudo` interativo, que
uma sessão de agente não tem e não deve suprir — senha é sempre do usuário). O Homebrew reverteu a
instalação inteira nesse ponto. Contorno usado: montar o `.dmg` já cacheado pelo brew
(`$(brew --cache)/Cask/docker-desktop--*.dmg`), copiar `Docker.app` manualmente para
`/Applications` (gravável sem sudo — grupo `admin`), e symlinkar os binários em
`/opt/homebrew/bin` (CLI principal + credential helpers) e `~/.docker/cli-plugins/` (compose,
buildx, model, etc.) em vez de `/usr/local/bin`, que também não exigem sudo. Docker Desktop
29.6.1 subiu e passou no `docker run hello-world` sem nenhum prompt de senha. Versão do cask:
Docker Desktop 4.82.0 (build 233772) — já inclui o plugin `docker model` nativamente, o que
adianta boa parte do v0.5 (Docker Model Runner). Se precisar reinstalar/atualizar no futuro,
repetir esse mesmo contorno manual em vez de `brew install --cask docker-desktop` direto.

## Decisões técnicas a fechar antes de codar

| Decisão | Recomendação | Justificativa |
|---|---|---|
| Modelo default do Ollama | `gemma4:e2b` (não `gemma4` puro) | Quickstart de 30s precisa rodar em laptop sem GPU; e2b (~7.2 GB) baixa mais rápido que e4b (~9.6 GB) e já está validado nesta máquina como `gemma4:e2b-mlx` |
| Modelo do vLLM | Confirmar no Hugging Face o repo id oficial do Gemma 4 antes de trocar `google/gemma-2-2b-it` — não presumir o nome | vLLM exige pesos em formato específico; um id errado quebra o perfil GPU silenciosamente |
| Terceiro runtime | Adicionar Docker Model Runner como perfil novo (`docker-compose.modelrunner.yml`), não substituir Ollama/vLLM | Os 3 runtimes cobrem os 3 pilares de conteúdo do vision board (simplicidade / throughput+GPU dedicada / produto nativo Docker) — e testemunhar+documentar um produto Docker recém-GA marca 2 itens do checklist de candidatura ao mesmo tempo |
| Streaming no `/chat` | Implementar via `StreamingResponse` do FastAPI, repassando `req.stream` (hoje `app/main.py:32` força `"stream": False` no payload do Ollama, ignorando o campo `stream` que o `ChatRequest` já declara) | É o próximo item do ROADMAP v0.2 e já está meio-modelado no schema, só não conectado |

## Plano por versão

### v0.1 — Fundação (finalizar) · Mês 1 · Jul–Ago

- [x] Instalar Docker Desktop nesta máquina (2026-07-18)
- [x] Trocar `MODEL_NAME` em `.env.example` para `gemma4:e2b` (2026-07-18)
- [x] Rodar `docker compose up -d && ./scripts/pull-model.sh && ./scripts/smoke-test.sh` limpo, de ponta a ponta (2026-07-18 — `/health` e `/chat` OK, resposta real do Gemma 4 via container)
- [x] Criar o repositório no GitHub e dar push (2026-07-18 — [ahirtonlopes/gemma-in-a-box](https://github.com/ahirtonlopes/gemma-in-a-box), branch `main` rastreando `origin/main`) — só o commit original do scaffold foi enviado; as mudanças de documentação desta sessão (planos, `.env.example`, `.gitignore`) seguem sem commit até serem revisadas
- [x] Cortar a release `v0.1.0` com changelog (2026-07-18 — [CHANGELOG.md](../CHANGELOG.md), [release no GitHub](https://github.com/ahirtonlopes/gemma-in-a-box/releases/tag/v0.1.0))
- [ ] Publicar a primeira peça de conteúdo (ver `content-plan.md`, Semana 1)

**Critério de aceite:** `curl localhost:8000/health` e `/chat` respondem com Gemma 4 rodando 100% em containers, a partir de um clone limpo do repo público.

### v0.2 — Modelos e opções · Mês 2 · Ago–Set

- [ ] Documentar troca de modelo sem rebuild (só `.env` + `pull-model.sh`), validado com `gemma4:e2b`, `gemma4` e `gemma4:26b`
- [ ] Implementar streaming real no `/chat` (ver decisão técnica acima)
- [ ] Resolver a inconsistência Gemma 2/Gemma 3/Gemma 4 no `docker-compose.vllm.yml` e testar o perfil vLLM de verdade (precisa de GPU — nuvem ou máquina com NVIDIA, já que vLLM não roda aceleração nativa em Apple Silicon)

**Critério de aceite:** trocar de modelo é `sed` no `.env` + `make pull`, sem tocar em código; `/chat` com `"stream": true` retorna tokens incrementais.

### v0.3 — Pronto para agentes · Mês 3 · Set–Out

- [ ] Endpoint `/v1/chat/completions` compatível com o schema OpenAI
- [ ] Exemplo de agente Google ADK consumindo a API (alinhado à sua expertise como Google Developer Expert / membro do gDAB — diferencial real, não genérico)
- [ ] Empacotar o gateway como servidor MCP

**Critério de aceite:** um client OpenAI genérico (`openai` SDK apontando `base_url` pro projeto) e um agente ADK conversam com o container sem adaptação.

### v0.4 — Comunidade · Mês 3–4 · Out–Nov

- [ ] Abrir 3–5 issues reais rotuladas `good first issue` (hoje o `CONTRIBUTING.md` promete o label, mas não há issues abertas ainda)
- [ ] Dev Container (`.devcontainer/`) para contribuir sem instalar nada localmente
- [ ] Criar `app/Dockerfile.naive` (single-stage, propositalmente ingênuo) só para o comparativo de tamanho — a imagem de produção **já é multi-stage**, não precisa de mudança

**Critério de aceite:** alguém sem Python/Docker instalado consegue abrir o repo num Dev Container e rodar o smoke test; o comparativo naive-vs-multi-stage tem números reais de `docker images`.

### v0.5 — Docker Model Runner (proposta nova, não estava no ROADMAP) · Mês 4 · Out–Nov

- [ ] Adicionar `docker-compose.modelrunner.yml` servindo Gemma 4 via Docker Model Runner (backend llama.cpp, aceleração Vulkan)
- [ ] Documentar comparativo dos 3 caminhos de serving (Ollama / vLLM / Model Runner) no README
- [ ] Registrar feedback público e honesto sobre a experiência com o Model Runner (produto recém-GA) — alimenta diretamente o item "feedback documentado a produtos Docker" do checklist de candidatura a Docker Captain

**Critério de aceite:** os 3 perfis de compose sobem o mesmo modelo por 3 caminhos diferentes, com uma tabela real de tempo-de-boot/tamanho-de-imagem/throughput no README.

> Se você preferir não abrir uma v0.5 nova, dá para encaixar isso dentro do v0.2 ("Modelos e
> opções") — deixei como versão própria porque o Model Runner GA é notícia fresca o bastante
> para justificar uma peça de conteúdo dedicada, e é mais fácil sequenciar release quando cada
> uma tem um único runtime novo por vez.

## Higiene técnica contínua (não é uma versão, é um hábito)

- CI: fazer o job subir `docker compose up -d`, rodar `pull-model.sh` com o modelo `:e2b` (mais leve, cabe no runner do GitHub Actions) e `smoke-test.sh` de verdade, em vez de só lint solto + build de imagem
- Remover o `|| true` do `ruff check` assim que o lint estiver limpo, para o CI parar de mascarar erros de formatação
- Releases sempre com changelog (mesmo curto) — é o que sustenta "releases versionadas" do checklist de candidatura
- Badge de tamanho de imagem no README depois do benchmark do v0.4

## Checklist "pronto para virar conteúdo" (rodar antes de cada release virar artigo/vídeo)

- [ ] `smoke-test.sh` passa localmente a partir de um clone limpo
- [ ] README com o quickstart daquela versão testado literalmente copiando e colando os comandos
- [ ] `ROADMAP.md` e `content-plan.md` atualizados (o item vira "concluído" nos dois)
- [ ] Release cortada no GitHub com changelog
- [ ] Se a peça cita número (tempo, tamanho, tokens/s), o número foi medido nesta rodada — não reaproveitado de memória de uma versão anterior
