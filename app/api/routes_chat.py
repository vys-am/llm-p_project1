# HTTP-эндпоинты чата 

from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.chat import ChatRequest, ChatResponse
#from app.schemas.user import UserPublic
from app.api.deps import get_chat_usecase, get_current_user_id
from app.usecases.chat import ChatUseCase
from app.core.errors import ExternalServiceError

router = APIRouter()

@router.post("/", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    user_id: Annotated[int, Depends(get_current_user_id)],
    chat_usecase: Annotated[ChatUseCase, Depends(get_chat_usecase)]
):
    try:
        answer, used_model = await chat_usecase.ask(
            user_id=user_id,
            prompt=request.prompt,
            system=request.system,
            max_history=request.max_history
        )
        return ChatResponse(answer=answer, model_used=used_model)
    except ExternalServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"LLM service error: {str(e)}"
        )

@router.get("/history", response_model=List[dict])
async def get_history(
    user_id: Annotated[int, Depends(get_current_user_id)],
    chat_usecase: Annotated[ChatUseCase, Depends(get_chat_usecase)],
    limit: int = 50
):
    messages = await chat_usecase.get_history(user_id, limit)
    return [
        {"role": msg.role, "content": msg.content, "created_at": msg.created_at.isoformat()}
        for msg in messages
    ]

@router.delete("/history", status_code=status.HTTP_204_NO_CONTENT)
async def clear_history(
    user_id: Annotated[int, Depends(get_current_user_id)],
    chat_usecase: Annotated[ChatUseCase, Depends(get_chat_usecase)]
):
    await chat_usecase.clear_history(user_id)