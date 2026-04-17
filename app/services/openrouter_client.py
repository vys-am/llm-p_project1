# клиент для OpenRouter

from typing import List, Dict
import httpx
from app.core.config import settings
from app.core.errors import ExternalServiceError


class OpenRouterClient:
    def __init__(self):
        self.base_url = settings.OPENROUTER_BASE_URL
        self.api_key = settings.OPENROUTER_API_KEY
        self.model = settings.OPENROUTER_MODEL
    
    def _get_headers(self) -> Dict[str, str]:
        # заголовки для запроса к OpenRouter
        return {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": settings.OPENROUTER_SITE_URL,
            "X-Title": settings.OPENROUTER_APP_NAME,
            "Content-Type": "application/json"
        }
    
    async def chat_completion(self, messages: List[Dict[str, str]]) -> tuple[str, str]:
        # запрос к OpenRouter и возвращает ответ модели + upd возвращаем название модели
        url = f"{self.base_url}/chat/completions"
        
        payload = {
            "model": self.model,
            "messages": messages
        }
        
        async with httpx.AsyncClient(timeout=60.0) as client:
            try:
                response = await client.post(
                    url,
                    headers=self._get_headers(),
                    json=payload
                )
                
                if response.status_code != 200:
                    raise ExternalServiceError(
                        f"OpenRouter error: {response.status_code} - {response.text}"
                    )
                
                data = response.json()
                # в ответ хочу сам ответ и название используемой модели (тк использую автовыбор модели)
                answer = data["choices"][0]["message"]["content"]
                used_model = data.get("model", self.model)
                
                return answer, used_model
                
            except httpx.TimeoutException:
                raise ExternalServiceError("OpenRouter request timeout")
            except httpx.RequestError as e:
                raise ExternalServiceError(f"OpenRouter request failed: {str(e)}")