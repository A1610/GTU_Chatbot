"""
Pydantic models for API request/response validation
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime


class ChatMessage(BaseModel):
    """Single chat message"""
    role: str = Field(..., description="Message role: 'user' or 'assistant'")
    content: str = Field(..., description="Message content")
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)


class ChatRequest(BaseModel):
    """Chat API request"""
    message: str = Field(..., min_length=1, max_length=2000, description="User message")
    conversation_history: List[ChatMessage] = Field(default_factory=list, description="Previous messages")
    stream: bool = Field(default=True, description="Enable streaming responses")


class ChatResponse(BaseModel):
    """Chat API response (non-streaming)"""
    response: str = Field(..., description="Assistant response")
    sources: List[Dict[str, Any]] = Field(default_factory=list, description="Source citations")
    processing_time: float = Field(..., description="Response generation time in seconds")


class HealthStatus(BaseModel):
    """Health check response"""
    status: str = Field(..., description="Service status: 'healthy' or 'unhealthy'")
    service: str = Field(..., description="Service name")
    details: Optional[Dict[str, Any]] = Field(default=None, description="Additional details")
    timestamp: datetime = Field(default_factory=datetime.now)


class ScrapeStatus(BaseModel):
    """Web scraping status"""
    status: str = Field(..., description="Scraping status")
    last_scrape: Optional[datetime] = Field(None, description="Last scrape timestamp")
    documents_count: int = Field(0, description="Number of documents scraped")
    errors: List[str] = Field(default_factory=list, description="Scraping errors")


class VectorDBStats(BaseModel):
    """Vector database statistics"""
    total_documents: int = Field(..., description="Total documents in database")
    collections: List[str] = Field(..., description="Available collections")
    last_updated: Optional[datetime] = Field(None, description="Last update timestamp")


class ScrapedDocument(BaseModel):
    """Scraped document structure"""
    title: str = Field(..., description="Document title")
    content: str = Field(..., description="Document content")
    url: str = Field(..., description="Source URL")
    date: Optional[str] = Field(None, description="Document date")
    category: str = Field(..., description="Document category (notification, result, admission)")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    scraped_at: datetime = Field(default_factory=datetime.now)


class AdminResponse(BaseModel):
    """Generic admin action response"""
    success: bool = Field(..., description="Action success status")
    message: str = Field(..., description="Response message")
    data: Optional[Dict[str, Any]] = Field(default=None, description="Additional data")
