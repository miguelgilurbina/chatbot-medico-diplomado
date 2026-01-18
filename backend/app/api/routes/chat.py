from fastapi import APIRouter, HTTPException
from app.api.models import ChatRequest, ChatResponse, ErrorResponse
from app.services.agent_service import agent_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest):
    """
    Main chat endpoint for conversational interaction.

    Accepts a user message and returns the agent's response with sources.
    Maintains conversation history using session_id.

    Args:
        request: ChatRequest with user_id, message, and optional session_id

    Returns:
        ChatResponse with answer, session_id, and sources

    Example:
        ```json
        {
            "user_id": "user_123",
            "message": "¿Qué farmacias están de turno en Providencia?",
            "session_id": "session_abc"
        }
        ```
    """
    try:
        logger.info(f"Chat request from user {request.user_id}: {request.message[:50]}...")

        # Process message through agent service
        result = await agent_service.chat(
            user_id=request.user_id,
            message=request.message,
            session_id=request.session_id
        )

        return ChatResponse(**result)

    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing message: {str(e)}"
        )
