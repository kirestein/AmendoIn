# AmendoIn — Serviço Dedicado de IA (MVP)

MVP inicial para contrato compatível com backend atual:

- `GET /health`
- `POST /api/generate`

## Stack escolhida

- Python + FastAPI
- Bridge opcional para provider Ollama-compatible

## Requisitos

- Python 3.11+

## Setup local

1. Copie `.env.example` para `.env` e ajuste os valores.
2. Instale dependências:
   - `pip install -r requirements.txt`
3. Suba a API:
   - `uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload`

## Testes rápidos

### Health

`curl http://localhost:8000/health`

### Generate

`curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -H "x-api-key: trocar-por-segredo-forte" \
  -d '{"model":"qwen2.5:7b-instruct","prompt":"Explique RAG em 3 linhas","stream":false,"options":{"temperature":0.2}}'`

## Notas

- Sem `OLLAMA_BASE_URL`, o serviço responde em modo bootstrap para validação de integração.
- Com `OLLAMA_BASE_URL`, encaminha para `/api/generate` no provider configurado.
