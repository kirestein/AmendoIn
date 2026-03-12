from __future__ import annotations

from uuid import uuid4

import httpx
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import JSONResponse

from app.schemas import GenerateRequest, GenerateResponse
from app.settings import settings

app = FastAPI(title="IA Dedicada API", version="0.1.0")


def _check_api_key(authorization: str | None = Header(default=None), x_api_key: str | None = Header(default=None)) -> None:
    expected = settings.service_api_key
    if not expected:
        return

    bearer_value = ""
    if authorization and authorization.lower().startswith("bearer "):
        bearer_value = authorization.split(" ", 1)[1].strip()

    if x_api_key == expected or bearer_value == expected:
        return

    raise HTTPException(status_code=401, detail="Unauthorized")


@app.middleware("http")
async def request_context(request: Request, call_next):
    request_id = request.headers.get("x-request-id", str(uuid4()))
    response = await call_next(request)
    response.headers["x-request-id"] = request_id
    return response


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": settings.service_name}


async def _generate_via_ollama(req: GenerateRequest) -> str:
    if not settings.ollama_base_url:
        return f"[MODO_BOOTSTRAP] Serviço ativo. Prompt recebido: {req.prompt[:300]}"

    payload = {
        "model": req.model or settings.ollama_model,
        "prompt": req.prompt,
        "stream": False,
        "options": {
            "temperature": req.options.temperature if req.options and req.options.temperature is not None else settings.llm_temperature
        },
    }

    timeout = httpx.Timeout(settings.llm_timeout_seconds)
    async with httpx.AsyncClient(timeout=timeout) as client:
        resp = await client.post(f"{settings.ollama_base_url.rstrip('/')}/api/generate", json=payload)
        if resp.status_code >= 400:
            raise HTTPException(status_code=502, detail=f"Provider error: {resp.text[:300]}")
        data = resp.json()

    output = data.get("response")
    if not output:
        raise HTTPException(status_code=502, detail="Provider returned empty response")

    return output


@app.post("/api/generate", response_model=GenerateResponse, dependencies=[Depends(_check_api_key)])
async def generate(req: GenerateRequest) -> GenerateResponse:
    try:
        text = await _generate_via_ollama(req)
        return GenerateResponse(response=text)
    except HTTPException:
        raise
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=f"Internal error: {exc}") from exc


@app.exception_handler(HTTPException)
async def http_error_handler(_request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": {"message": exc.detail, "status": exc.status_code}})
