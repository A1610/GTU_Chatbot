"""
FastAPI main application
"""
import sys
from pathlib import Path

# Add parent directory to Python path for imports
backend_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(backend_dir.parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from backend.api.routes import chat, admin, health
from backend.scrapers.scheduler import get_scheduler
from backend.config import settings, ensure_directories
from backend.utils.logger import setup_logger

logger = setup_logger("main")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan events
    """
    # Startup
    logger.info("Starting GTU Virtual Assistant API...")
    
    # Ensure directories exist
    ensure_directories()
    
    # Start scraping scheduler
    scheduler = get_scheduler()
    scheduler.start()
    logger.info("Scraping scheduler started")
    
    yield
    
    # Shutdown
    logger.info("Shutting down GTU Virtual Assistant API...")
    scheduler.stop()
    logger.info("Scraping scheduler stopped")


# Create FastAPI app
app = FastAPI(
    title="GTU Virtual Assistant API",
    description="RAG-powered chatbot for Gujarat Technological University with real-time web scraping",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(chat.router)
app.include_router(admin.router)
app.include_router(health.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "GTU Virtual Assistant API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True,
        log_level=settings.log_level.lower()
    )
