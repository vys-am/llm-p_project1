# репозиторий пользователей

from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import User

class UserRepository:
    def __init__(self, session: AsyncSession):
        self._session = session
    
    async def get_by_email(self, email: str) -> Optional[User]:
        # получить пользователя по email
        result = await self._session.execute(
            select(User).where(User.email == email)
        )
        return result.scalar_one_or_none()
    
    async def get_by_id(self, user_id: int) -> Optional[User]:
        # получить пользователя по id
        result = await self._session.execute(
            select(User).where(User.id == user_id)
        )
        return result.scalar_one_or_none()
    
    async def create(self, email: str, password_hash: str, role: str = "user") -> User:
        # создать нового пользователя
        user = User(
            email=email,
            password_hash=password_hash,
            role=role
        )
        self._session.add(user)
        await self._session.commit()
        await self._session.refresh(user)
        return user