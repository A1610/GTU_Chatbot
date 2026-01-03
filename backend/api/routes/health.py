"""
Health check API routes
"""
from fastapi import APIRouter
from backend.models.schemas import HealthStatus
from backend.services.ollama_service import get_ollama_service
from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger

logger = setup_logger("health_routes")
router = APIRouter(prefix="/api/health", tags=["health"])


@router.get("/", response_model=HealthStatus)
async def health_check():
    """
    Overall system health check
    
    Returns:
        System health status
    """
    try:
        # Check Ollama
        ollama_service = get_ollama_service()
        ollama_healthy = ollama_service.health_check()
        
        # Check Vector DB
        vector_db = get_vector_db_service()
        db_stats = vector_db.get_stats()
        db_healthy = db_stats['total_documents'] >= 0  # Can access stats
        
        overall_healthy = ollama_healthy and db_healthy
        
        return HealthStatus(
            status="healthy" if overall_healthy else "unhealthy",
            service="GTU Virtual Assistant",
            details={
                "ollama": "healthy" if ollama_healthy else "unhealthy",
                "vector_db": "healthy" if db_healthy else "unhealthy",
                "total_documents": db_stats['total_documents']
            }
        )
        
    except Exception as e:
        logger.error(f"Health check error: {e}")
        return HealthStatus(
            status="unhealthy",
            service="GTU Virtual Assistant",
            details={"error": str(e)}
        )


@router.get("/ollama", response_model=HealthStatus)
async def ollama_health():
    """
    Ollama service health check
    
    Returns:
        Ollama health status
    """
    try:
        ollama_service = get_ollama_service()
        is_healthy = ollama_service.health_check()
        
        return HealthStatus(
            status="healthy" if is_healthy else "unhealthy",
            service="Ollama LLM",
            details={"model": ollama_service.model}
        )
        
    except Exception as e:
        logger.error(f"Ollama health check error: {e}")
        return HealthStatus(
            status="unhealthy",
            service="Ollama LLM",
            details={"error": str(e)}
        )


@router.get("/vectordb", response_model=HealthStatus)
async def vectordb_health():
    """
    Vector database health check
    
    Returns:
        Vector DB health status
    """
    try:
        vector_db = get_vector_db_service()
        stats = vector_db.get_stats()
        
        return HealthStatus(
            status="healthy",
            service="ChromaDB Vector Database",
            details=stats
        )
        
    except Exception as e:
        logger.error(f"Vector DB health check error: {e}")
        return HealthStatus(
            status="unhealthy",
            service="ChromaDB Vector Database",
            details={"error": str(e)}
        )
