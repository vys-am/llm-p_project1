# dependency injection дял моего апи

from typing import Annotated
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal
from app.repositories.users import UserRepository
from app.repositories.chat_messages import ChatMessageRepository
from app.services.openrouter_client import OpenRouterClient
from app.usecases.auth import AuthUseCase
from app.usecases.chat import ChatUseCase
from app.core.security import decode_token
from app.core.errors import UnauthorizedError

# настройка OAuth2 для Swagger UI
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_db() -> AsyncSession:
    # генератор сессии базы данных
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

async def get_current_user_id(token: Annotated[str, Depends(oauth2_scheme)]) -> int:
    # user_id из токена
    try:
        payload = decode_token(token)
        user_id = int(payload.get("sub"))
        return user_id
    except UnauthorizedError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )

# dependency для репозиториев и usecase ()
async def get_user_repo(db: Annotated[AsyncSession, Depends(get_db)]) -> UserRepository:
    return UserRepository(db)

async def get_message_repo(db: Annotated[AsyncSession, Depends(get_db)]) -> ChatMessageRepository:
    return ChatMessageRepository(db)

async def get_llm_client() -> OpenRouterClient:
    return OpenRouterClient()

async def get_auth_usecase(
    user_repo: Annotated[UserRepository, Depends(get_user_repo)]
) -> AuthUseCase:
    return AuthUseCase(user_repo)

async def get_chat_usecase(
    message_repo: Annotated[ChatMessageRepository, Depends(get_message_repo)],
    llm_client: Annotated[OpenRouterClient, Depends(get_llm_client)]
) -> ChatUseCase:
    return ChatUseCase(message_repo, llm_client)