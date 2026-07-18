# Plano de Conteúdo

Calendário editorial de 6 meses (Jul/2026 → Jan/2027), amarrando três coisas que até agora
viviam em documentos separados:

- a meta de **~24 peças de conteúdo / ritmo de 1 artigo + 1 vídeo por semana ativa**
  (`docs/vision-board.html`, `docs/Plano-Docker-Captain-GitHub-Star.docx`);
- os marcos técnicos reais do projeto (`ROADMAP.md`, detalhado em `docs/IMPLEMENTATION_PLAN.md`);
- os 3 pilares de conteúdo já definidos: **servir modelos em containers**, **dev workflow para
  ML** e **stacks completas de AI**.

Regra simples: toda nova feature relevante do projeto vira uma linha aqui (convenção já fixada em
`CLAUDE.md`). Nas semanas sem release grande, o conteúdo vem dos pilares — não precisa de
feature nova para ter o que publicar.

## Cadência por canal

| Canal | Frequência | Formato |
|---|---|---|
| YouTube | 1/semana | Demos e tutoriais de 8–15 min; todo vídeo também vira a base de um artigo |
| Blog / Artigos | 1/semana | Deep-dive técnico no blog pessoal + cross-post em dev.to/Medium (SEO, conta para o critério de views do Docker Captain) |
| LinkedIn + X | 3–5/semana | Dicas rápidas, threads, bastidores ("codando com o Claude"), engajamento com a comunidade Docker/GitHub |

Ganchos de distribuição: reaproveitar cada vídeo como base do artigo (e vice-versa); marcar
`@Docker` e usar `#Docker #LLM #Gemma`; convidar a comunidade a abrir issues/PRs — engajamento é
sinal direto para os dois prêmios.

## Mês 1 — Fundação (Jul–Ago) · arranque, cadência ainda não é semanal

| Semana | Artigo | Vídeo / formato | Pilar | Amarração técnica |
|---|---|---|---|---|
| S1 | "Gemma 4 já está aqui: atualizando o gemma-in-a-box para o modelo mais novo do Google" | Demo: `docker compose up` → primeiro token, já com Gemma 4 | Servir modelos | v0.1 fechado + troca de modelo padrão |
| S2 | "Do zero ao primeiro token: containerizando um LLM em 30 segundos com Docker Compose" | Screencast do quickstart do README, sem cortes | Servir modelos | v0.1 release |
| S3–4 | "Por que Ollama (e não vLLM) como default do meu projeto Docker + LLM" — trade-offs da decisão de arquitetura | Vídeo curto nativo (LinkedIn/X): bastidores "codando com o Claude" | Dev workflow | Decisão técnica de v0.1 |

## Mês 2 — Consistência (Ago–Set) · cadência semanal firma, série "Containers for AI" começa

| Semana | Artigo | Vídeo / formato | Pilar | Amarração técnica |
|---|---|---|---|---|
| S5 | "Ollama vs. vLLM: dois runtimes, um Gemma, quem vence em vazão?" | Comparativo prático de tokens/s lado a lado | Servir modelos | v0.2 |
| S6 | "Streaming de tokens em FastAPI: por que seu endpoint de LLM não devia esperar a resposta inteira" | Antes/depois do `/chat` com e sem `stream` | Dev workflow | v0.2 (streaming) |
| S7 | "Um `.env`, três modelos: trocando o cérebro do seu container sem rebuild" | Troca de `MODEL_NAME` ao vivo: e2b → e4b → 26b | Servir modelos | v0.2 (multi-modelo via env) |
| S8 | "Docker Model Runner chegou à GA: o serving nativo do Docker vale a pena pro seu LLM?" — review hands-on, honesto | Model Runner rodando Gemma 4 lado a lado com Ollama | Servir modelos | v0.5 (proposta) — feedback público a produto Docker |

## Mês 3 — Amplificação (Set–Out) · guest post, primeiras issues externas

| Semana | Artigo | Vídeo / formato | Pilar | Amarração técnica |
|---|---|---|---|---|
| S9 | "Sua API de LLM fala a língua da OpenAI? Compatibilidade que desbloqueia qualquer agente" | Testando `/v1/chat/completions` com um client OpenAI genérico | Stacks completas | v0.3 |
| S10 | "Um agente Google ADK conversando com meu próprio container" | Demo do agente ADK ponta a ponta | Stacks completas | v0.3 — expertise pessoal em Google ADK |
| S11 | Guest post / colaboração com outro criador (tema a combinar) | — | — | Item do checklist Mês 3 |
| S12 | "Publiquei minhas primeiras 'good first issues': o que aprendi tentando atrair contribuidores" | Tour curto pelas issues abertas | Comunidade | v0.4 |

## Mês 4 — Autoridade (Out–Nov) · release marcante + talk

| Semana | Artigo | Vídeo / formato | Pilar | Amarração técnica |
|---|---|---|---|---|
| S13 | "Empacotando o gemma-in-a-box como servidor MCP" | MCP em ação com um client real | Stacks completas | v0.3 (MCP) |
| S14 | "Sua imagem de LLM está inflada? Multi-stage builds na prática, com números" | Cortando o tamanho da imagem ao vivo, cronômetro na tela | Dev workflow | v0.4 (naive vs. multi-stage) |
| S15 | Talk / meetup (gravar e reaproveitar como vídeo) | — | — | Item do checklist Mês 4 |
| S16 | "Um release, um artigo, um vídeo: o que 4 meses de gemma-in-a-box me ensinaram" — retrospectiva com métricas reais | — | Meta | Consolida dossiê de views/depoimentos |

## Mês 5 — Networking dirigido (Nov–Dez) · desacelera produto, foco em rede

| Semana | Artigo | Vídeo / formato | Pilar | Amarração técnica |
|---|---|---|---|---|
| S17 | "Dev Container pro gemma-in-a-box: contribua sem instalar nada localmente" | Abrindo o projeto num Dev Container do zero | Dev workflow | v0.4 |
| S18 | Spotlight de comunidade — destacar um contribuidor real (se já houver PR aceito) | — | Comunidade | Evidência para GitHub Star |
| S19 (se houver folga) | Segunda talk / participação em evento | Reaproveitar como vídeo | — | Item do checklist Mês 5 |

## Mês 6 — Candidatura (Dez–Jan) · consolidação, pouco conteúdo novo

| Semana | Artigo | Vídeo / formato | Pilar | Amarração técnica |
|---|---|---|---|---|
| S20 | "6 meses containerizando LLMs em público: números, aprendizados e o que vem em 2027" — usa as métricas-norte do vision board como estrutura | Recap em vídeo, reaproveitando clipes anteriores | Meta | Fecha o dossiê de candidatura |
| S21 | "Roadmap 2027 do gemma-in-a-box" — abre o próximo ciclo, mantém o projeto vivo pós-candidatura | — | Meta | Planejamento de continuidade |

## Contagem

21 peças nomeadas (artigo e/ou vídeo) + 2 talks + 1 guest post + 1 spotlight de comunidade ≈ 24–25
peças, batendo a meta do vision board sem forçar conteúdo raso nas semanas mais fracas (Mês 5–6,
onde o objetivo real é rede e consolidação, não volume).

**Regra de atualização:** toda vez que uma versão do `ROADMAP.md` for concluída antes ou depois do
previsto, reajustar as semanas deste calendário — as semanas são relativas ao início real de cada
mês de execução, não datas de calendário fixas.
