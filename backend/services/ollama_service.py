"""
Ollama LLM service for chat completions
"""
import ollama
from typing import AsyncGenerator, List, Dict, Any
from backend.config import settings
from backend.utils.logger import setup_logger

logger = setup_logger("ollama_service")


class OllamaService:
    """Service for Ollama LLM interactions"""
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """Initialize Ollama client"""
        if self._initialized:
            return
        
        logger.info(f"Initializing Ollama service with model: {settings.ollama_model}")
        
        try:
            self.client = ollama.Client(host=settings.ollama_base_url)
            self.model = settings.ollama_model
            self._initialized = True
            
            # Test connection
            self.health_check()
            
        except Exception as e:
            logger.error(f"Failed to initialize Ollama service: {e}")
            raise
    
    def health_check(self) -> bool:
        """
        Check if Ollama service is available
        
        Returns:
            True if healthy, False otherwise
        """
        try:
            # Try to list models as a health check
            models = self.client.list()
            logger.info(f"Ollama service healthy. Available models: {len(models.get('models', []))}")
            return True
        except Exception as e:
            logger.error(f"Ollama health check failed: {e}")
            return False
    
    async def chat_stream(
        self,
        message: str,
        system_prompt: str = None,
        conversation_history: List[Dict[str, str]] = None,
        context: str = None
    ) -> AsyncGenerator[str, None]:
        """
        Stream chat responses from Ollama
        
        Args:
            message: User message
            system_prompt: System prompt for the model
            conversation_history: Previous conversation messages
            context: Additional context (e.g., from RAG)
            
        Yields:
            Response chunks
        """
        try:
            # Build messages list
            messages = []
            
            # Add system prompt
            if system_prompt:
                messages.append({
                    'role': 'system',
                    'content': system_prompt
                })
            
            # Add conversation history
            if conversation_history:
                # Limit history to last 6 messages to avoid token limits
                for msg in conversation_history[-6:]:
                    # Handle both dict and ChatMessage objects
                    if hasattr(msg, 'role'):
                        # It's a ChatMessage object
                        messages.append({
                            'role': msg.role,
                            'content': msg.content
                        })
                    else:
                        # It's a dict
                        messages.append({
                            'role': msg.get('role', 'user'),
                            'content': msg.get('content', '')
                        })
            
            # Add context if provided
            if context:
                enhanced_message = f"Context Information:\n{context}\n\nUser Question: {message}"
            else:
                enhanced_message = message
            
            # Add current message
            messages.append({
                'role': 'user',
                'content': enhanced_message
            })
            
            logger.info(f"Streaming chat with {len(messages)} messages")
            
            # Stream response
            stream = self.client.chat(
                model=self.model,
                messages=messages,
                stream=True
            )
            
            for chunk in stream:
                if 'message' in chunk and 'content' in chunk['message']:
                    yield chunk['message']['content']
                    
        except Exception as e:
            logger.error(f"Error during chat streaming: {e}")
            yield f"\n\nError: Unable to generate response. Please try again."
    
    async def chat(
        self,
        message: str,
        system_prompt: str = None,
        conversation_history: List[Dict[str, str]] = None,
        context: str = None
    ) -> str:
        """
        Non-streaming chat with Ollama
        
        Args:
            message: User message
            system_prompt: System prompt
            conversation_history: Previous messages
            context: Additional context
            
        Returns:
            Complete response
        """
        response_parts = []
        
        async for chunk in self.chat_stream(message, system_prompt, conversation_history, context):
            response_parts.append(chunk)
        
        return ''.join(response_parts)


# Global singleton instance
_ollama_service = None


def get_ollama_service() -> OllamaService:
    """Get Ollama service instance"""
    global _ollama_service
    if _ollama_service is None:
        _ollama_service = OllamaService()
    return _ollama_service
