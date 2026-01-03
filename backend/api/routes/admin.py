"""
Admin API routes for scraping management
"""
from fastapi import APIRouter, HTTPException
from backend.models.schemas import AdminResponse, ScrapeStatus, VectorDBStats
from backend.scrapers.scheduler import get_scheduler
from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger

logger = setup_logger("admin_routes")
router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.post("/scrape/trigger", response_model=AdminResponse)
async def trigger_scraping():
    """
    Manually trigger web scraping
    
    Returns:
        Scraping status and result
    """
    logger.info("Manual scraping triggered via API")
    
    try:
        scheduler = get_scheduler()
        status = scheduler.trigger_manual_scrape()
        
        return AdminResponse(
            success=True,
            message=f"Scraping completed. Documents scraped: {status['documents_scraped']}",
            data=status
        )
        
    except Exception as e:
        logger.error(f"Error triggering scraping: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/scrape/status", response_model=ScrapeStatus)
async def get_scrape_status():
    """
    Get last scraping status
    
    Returns:
        Scraping status information
    """
    try:
        scheduler = get_scheduler()
        status = scheduler.get_status()
        
        return ScrapeStatus(
            status="completed" if status['timestamp'] else "pending",
            last_scrape=status['timestamp'],
            documents_count=status.get('documents_scraped', 0),
            errors=status.get('errors', [])
        )
        
    except Exception as e:
        logger.error(f"Error getting scrape status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/db/stats", response_model=VectorDBStats)
async def get_db_stats():
    """
    Get vector database statistics
    
    Returns:
        Database statistics
    """
    try:
        vector_db = get_vector_db_service()
        stats = vector_db.get_stats()
        
        return VectorDBStats(
            total_documents=stats['total_documents'],
            collections=list(stats['collections'].keys()),
            last_updated=None  # Can be enhanced with actual timestamp
        )
        
    except Exception as e:
        logger.error(f"Error getting DB stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))
