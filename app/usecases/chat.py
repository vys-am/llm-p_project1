# бизнес-логика общения с LLM

from typing import Optional, List, Dict
from app.repositories.chat_messages import ChatMessageRepository
from app.services.openrouter_client import OpenRouterClient

class ChatUseCase:
    def __init__(self, message_repo: ChatMessageRepository, llm_client: OpenRouterClient):
        self._message_repo = message_repo
        self._llm_client = llm_client
    
    async def ask(
        self, 
        user_id: int, 
        prompt: str, 
        system: Optional[str] = None,
        max_history: int = 10
    ) -> tuple[str, str]:
        # обработка запроса к LLM с сохранением истории
        
        # сохраняем запрос
        await self._message_repo.add_message(user_id, "user", prompt)
        
        # собираю запрос для модели
        messages: List[Dict[str, str]] = []
        
        # инструкция при необходимости
        if system:
            messages.append({"role": "system", "content": system.strip()})
        
        # история сообщений
        history = await self._message_repo.get_recent_messages(user_id, max_history)
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})
        
        # вызов модели
        answer, used_model = await self._llm_client.chat_completion(messages)
        
        # ответ сохраняем
        await self._message_repo.add_message(user_id, "assistant", answer)
        
        return answer, used_model
    
    async def get_history(self, user_id: int, limit: int = 50):
        # получить историю сообщений пользователя
        return await self._message_repo.get_recent_messages(user_id, limit)
    
    async def clear_history(self, user_id: int):
        # очистить историю чата пользователя
        await self._message_repo.delete_user_history(user_id)