"""
RAG (Retrieval-Augmented Generation) service
Combines vector search with LLM generation
"""
from typing import List, Dict, Any, AsyncGenerator, Optional
import asyncio
from backend.services.vector_db_service import get_vector_db_service
from backend.services.ollama_service import get_ollama_service
from backend.services.knowledge_base import search_static_knowledge
from backend.services.query_cache import get_query_cache
from backend.services.query_classifier import get_query_classifier
from backend.services.relevance_filter import get_relevance_filter
from backend.utils.logger import setup_logger

logger = setup_logger("rag_service")


# GTU Virtual Assistant system prompt
SYSTEM_PROMPT = """You are GTU Virtual Assistant for Gujarat Technological University.

⚠️ CRITICAL RULES - MUST FOLLOW:

1. ONLY use information from "Context Information" provided below
2. NEVER use your training data or knowledge cutoff
3. NEVER mention "knowledge cutoff" or "September 2021" or any past dates
4. Current year is 2025 - treat all information as current
5. If context doesn't have the answer, say: "I don't have this information. Please check GTU website: www.gtu.ac.in"

RESPONSE FORMAT:
- Maximum 3-4 lines
- Use arrows (→) for steps
- Use bullets (•) for lists
- NO paragraphs
- Be direct and specific

EXAMPLES:

Question: "How to check results?"
✅ CORRECT (using context):
Visit gturesults.in → Enter enrollment → Select semester → View results
✅ Available within 45 days

❌ WRONG (mentioning knowledge cutoff):
"Unfortunately, I cannot provide information due to my knowledge cutoff..."

Question: "Who is Vice Chancellor?"
✅ CORRECT (using context):
Prof. (Dr.) Navin Sheth
📧 Contact: registrar@gtu.edu.in

REMEMBER:
- Use ONLY the context provided in "Context Information"
- NO knowledge cutoff mentions
- Treat everything as current (2025)
- If no context: Direct to GTU website"""


class RAGService:
    """Service for RAG pipeline"""
    
    def __init__(self):
        """Initialize RAG service"""
        self.vector_db = get_vector_db_service()
        self.llm_service = get_ollama_service()
        self.cache = get_query_cache()
        self.classifier = get_query_classifier()
        self.relevance_filter = get_relevance_filter()
        logger.info("RAG service initialized with optimization layer")
    
    def _build_context(
        self,
        query: str,
        category: Optional[str] = None,
        n_results: int = 3
    ) -> tuple[str, List[Dict[str, Any]]]:
        """
        Build context from vector database search
        
        Args:
            query: User query
            category: Optional category filter
            n_results: Number of results to retrieve (default 3 for speed)
            
        Returns:
            Tuple of (context_string, sources)
        """
        # Use query classifier to determine best category if not provided
        if not category:
            category = self.classifier.classify(query)
            if category:
                logger.info(f"Auto-classified query to category: {category}")
        
        # Search vector database
        search_results = self.vector_db.search(
            query=query,
            category=category,
            n_results=n_results
        )
        
        if not search_results:
            logger.info("No vector DB results, using static knowledge base")
            static_info = search_static_knowledge(query)
            if static_info:
                return static_info, [{'source': 'GTU Knowledge Base', 'url': 'https://www.gtu.ac.in'}]
            return "", []
        
        # Build context from results
        context_parts = []
        sources = []
        MAX_DOC_CHARS = 500  # Limit each document for faster processing
        
        for i, result in enumerate(search_results, 1):
            doc = result['document']
            metadata = result['metadata']
            
            # Truncate document if too long
            if len(doc) > MAX_DOC_CHARS:
                doc = doc[:MAX_DOC_CHARS] + "..."
            
            # Add to context
            source_info = f"Source {i}: {metadata.get('title', 'GTU Document')}"
            if metadata.get('date'):
                source_info += f" (Date: {metadata['date']})"
            
            context_parts.append(f"{source_info}\n{doc}\n")
            
            # Add to sources list
            source = {
                'title': metadata.get('title', 'GTU Document'),
                'url': metadata.get('url', ''),
                'date': metadata.get('date'),
                'category': metadata.get('category'),
                'collection': result.get('collection')
            }
            sources.append(source)
        
        context_string = "\n".join(context_parts)
        logger.info(f"Built context from {len(sources)} sources")
        
        return context_string, sources
    
    async def query_stream(
        self,
        query: str,
        conversation_history: List[Dict[str, str]] = None,
        category: Optional[str] = None
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """
        Query with RAG and stream response
        
        Args:
            query: User query
            conversation_history: Previous conversation
            category: Optional category filter
            
        Yields:
            Response chunks with metadata
        """
        try:
            # Check cache first
            cached_result = self.cache.get(query)
            if cached_result:
                logger.info("Returning cached response")
                # Yield sources
                yield {
                    'type': 'sources',
                    'data': cached_result['sources']
                }
                # Yield cached response
                yield {
                    'type': 'content',
                    'data': cached_result['response']
                }
                return
            
            # Check if query is GTU-related
            if not self.relevance_filter.is_gtu_related(query):
                logger.info("Query is not GTU-related, returning apologetic response")
                non_gtu_response = self.relevance_filter.get_non_gtu_response()
                
                # Yield sources
                yield {
                    'type': 'sources',
                    'data': non_gtu_response['sources']
                }
                # Yield response
                yield {
                    'type': 'content',
                    'data': non_gtu_response['response']
                }
                return
            
            # Build context from vector database
            context, sources = self._build_context(query, category)
            
            # First yield sources
            yield {
                'type': 'sources',
                'data': sources
            }
            
            # Stream LLM response and collect for caching
            full_response = []
            async for chunk in self.llm_service.chat_stream(
                message=query,
                system_prompt=SYSTEM_PROMPT,
                conversation_history=conversation_history,
                context=context
            ):
                full_response.append(chunk)
                yield {
                    'type': 'content',
                    'data': chunk
                }
            
            # Cache the complete response
            if full_response:
                complete_response = ''.join(full_response)
                self.cache.set(query, complete_response, sources)
                logger.debug("Response cached for future queries")
                
        except Exception as e:
            logger.error(f"Error in RAG query: {e}")
            yield {
                'type': 'error',
                'data': str(e)
            }
    
    async def query(
        self,
        query: str,
        conversation_history: List[Dict[str, str]] = None,
        category: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Query with RAG (non-streaming)
        
        Args:
            query: User query
            conversation_history: Previous conversation
            category: Optional category filter
            
        Returns:
            Response dictionary with content and sources
        """
        # Check cache first
        cached_result = self.cache.get(query)
        if cached_result:
            logger.info("Returning cached response (non-streaming)")
            return cached_result
        
        # Check if query is GTU-related
        if not self.relevance_filter.is_gtu_related(query):
            logger.info("Query is not GTU-related (non-streaming)")
            return self.relevance_filter.get_non_gtu_response()
        
        # Build context
        context, sources = self._build_context(query, category)
        
        # Get LLM response
        response = await self.llm_service.chat(
            message=query,
            system_prompt=SYSTEM_PROMPT,
            conversation_history=conversation_history,
            context=context
        )
        
        # Cache the response
        self.cache.set(query, response, sources)
        
        return {
            'response': response,
            'sources': sources
        }


# Global instance
_rag_service = None


def get_rag_service() -> RAGService:
    """Get RAG service instance"""
    global _rag_service
    if _rag_service is None:
        _rag_service = RAGService()
    return _rag_service
