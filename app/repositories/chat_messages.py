# репозиторий сообщений

from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, delete
from app.db.models import ChatMessage

class ChatMessageRepository:
    def __init__(self, session: AsyncSession):
        self._session = session
    
    async def add_message(self, user_id: int, role: str, content: str) -> ChatMessage:
        # сохранить сообщение в базу
        message = ChatMessage(
            user_id=user_id,
            role=role,
            content=content
        )
        self._session.add(message)
        await self._session.commit()
        await self._session.refresh(message)
        return message
    
    async def get_recent_messages(self, user_id: int, limit: int = 10) -> List[ChatMessage]:
        # получить последние сообщения (у меня в настройке 50)
        result = await self._session.execute(
            select(ChatMessage)
            .where(ChatMessage.user_id == user_id)
            .order_by(desc(ChatMessage.created_at))
            .limit(limit)
        )
        # возвращаем в хронологическом порядке из бд
        messages = result.scalars().all()
        return list(reversed(messages))
    
    async def delete_user_history(self, user_id: int) -> None:
        # удаляем всю историю (должна быть пустота)
        await self._session.execute(
            delete(ChatMessage).where(ChatMessage.user_id == user_id)
        )
        await self._session.commit()