from fastapi import APIRouter

from app.models.request import ChatRequest
from app.models.response import ChatResponse
from app.services.chat_service import chat_service

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    answer = chat_service.chat(request.question)

    return ChatResponse(answer=answer)