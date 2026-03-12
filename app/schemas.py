from pydantic import BaseModel, Field


class GenerateOptions(BaseModel):
    temperature: float | None = Field(default=None, ge=0.0, le=2.0)


class GenerateRequest(BaseModel):
    model: str = "qwen2.5:7b-instruct"
    prompt: str = Field(min_length=1, max_length=12000)
    stream: bool = False
    options: GenerateOptions | None = None


class GenerateResponse(BaseModel):
    response: str
