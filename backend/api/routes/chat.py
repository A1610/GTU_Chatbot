"""
Chat API routes
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from typing import AsyncGenerator
import json
import time
from backend.models.schemas import ChatRequest, ChatResponse
from backend.services.rag_service import get_rag_service
from backend.utils.logger import setup_logger

logger = setup_logger("chat_routes")
router = APIRouter(prefix="/api/chat", tags=["chat"])


async def stream_response(query: str, conversation_history: list) -> AsyncGenerator[str, None]:
    """
    Stream SSE responses for chat
    
    Args:
        query: User query
        conversation_history: Previous messages
        
    Yields:
        Server-sent events
    """
    try:
        rag_service = get_rag_service()
        
        async for result in rag_service.query_stream(query, conversation_history):
            # Format as SSE
            event_data = json.dumps(result)
            yield f"data: {event_data}\n\n"
        
        # Send done event
        yield f"data: {json.dumps({'type': 'done'})}\n\n"
        
    except Exception as e:
        logger.error(f"Error in stream_response: {e}")
        error_event = json.dumps({'type': 'error', 'data': str(e)})
        yield f"data: {error_event}\n\n"


@router.post("/stream")
async def chat_stream(request: ChatRequest):
    """
    Streaming chat endpoint
    
    Args:
        request: Chat request with message and history
        
    Returns:
        Streaming response with SSE
    """
    logger.info(f"Streaming chat request: {request.message[:50]}...")
    
    try:
        return StreamingResponse(
            stream_response(request.message, request.conversation_history),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )
    except Exception as e:
        logger.error(f"Error in chat_stream: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Non-streaming chat endpoint
    
    Args:
        request: Chat request
        
    Returns:
        Chat response with sources
    """
    logger.info(f"Chat request: {request.message[:50]}...")
    
    try:
        start_time = time.time()
        rag_service = get_rag_service()
        
        result = await rag_service.query(
            query=request.message,
            conversation_history=request.conversation_history
        )
        
        processing_time = time.time() - start_time
        
        return ChatResponse(
            response=result['response'],
            sources=result['sources'],
            processing_time=processing_time
        )
        
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))
