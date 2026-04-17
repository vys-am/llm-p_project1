# схема запроса к чату и схема ответа через pydantic

from typing import Optional
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    prompt: str = Field(description="Текст запроса")
    system: Optional[str] = Field(default=None, description="Системная инструкция")
    max_history: int = Field(default=10, ge=1, le=50, description="Количество сообщений из истории")
    temperature: float = Field(default=0.7, ge=0.0, le=2.0, description="Креативность модели")

class ChatResponse(BaseModel):
    answer: str
    model_used: str = Field(description="Модель, которая использовалась для запроса")