"""
Configuration management for GTU Virtual Assistant
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Ollama Configuration
    ollama_model: str = "phi3:mini"
    ollama_base_url: str = "http://localhost:11434"
    ollama_timeout: int = 120
    
    # Vector Database
    vector_db_path: str = "./data/chromadb"
    embedding_model: str = "all-MiniLM-L6-v2"
    
    # Web Scraping
    scraping_schedule: str = "0 2 * * *"  # Cron format: Daily at 2 AM
    scraping_delay: int = 2  # Seconds between requests
    max_retries: int = 3
    
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    cors_origins: str = "http://localhost:8501,http://localhost:3000"
    
    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/app.log"
    
    # Performance Optimization
    cache_enabled: bool = True
    cache_ttl: int = 3600  # 1 hour in seconds
    cache_size: int = 100  # Maximum cached queries
    search_timeout: int = 5  # Vector search timeout in seconds
    llm_timeout: int = 15  # LLM generation timeout in seconds
    max_context_chars: int = 1500  # Maximum context size (500 per doc × 3 docs)
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins from comma-separated string"""
        return [origin.strip() for origin in self.cors_origins.split(",")]


# Global settings instance
settings = Settings()


# Create necessary directories
def ensure_directories():
    """Create required directories if they don't exist"""
    directories = [
        settings.vector_db_path,
        os.path.dirname(settings.log_file),
        "data/scraped",
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
