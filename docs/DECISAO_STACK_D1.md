# D1 — Decisão de Stack

Data: 12/03/2026

## Decisão

- Linguagem: Python
- Framework API: FastAPI
- Runtime de inferência: provider Ollama-compatible via HTTP (bridge)
- Modelo alvo: Qwen/Qwen2.5-7B-Instruct

## Motivos

1. Entrega rápida do contrato (`/health`, `/api/generate`).
2. Bom ecossistema para evolução RAG na fase 2.
3. Simplicidade para observabilidade e middlewares de segurança.

## Riscos

- Dependência de provider externo/local para inferência real.

## Mitigação

- Modo bootstrap no MVP para validar integração.
- Conector configurável por variável (`OLLAMA_BASE_URL`).
