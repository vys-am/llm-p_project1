#библиотеки
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes_auth import router as auth_router
from app.api.routes_chat import router as chat_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine

#старт фастапи
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        # create tables
        await conn.run_sync(Base.metadata.create_all)
    yield
    # стоп 
    await engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        lifespan=lifespan
    )
    
    # CORS для моих адресов
    if settings.BACKEND_CORS_ORIGINS:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.BACKEND_CORS_ORIGINS,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
    
    # роутеры
    app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
    app.include_router(chat_router, prefix="/chat", tags=["Chat"])
    
    # эндпоинт для check
    @app.get("/health")
    async def health_check():
        return {"status": "ok", "env": settings.ENV}
    
    return app


# старт фатапи
app = create_app()