"""
Base web scraper class with common functionality
"""
import time
import requests
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
from backend.utils.logger import setup_logger
from backend.config import settings

logger = setup_logger("base_scraper")


class BaseScraper(ABC):
    """Abstract base class for all web scrapers"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        self.delay = settings.scraping_delay
        self.max_retries = settings.max_retries
    
    def fetch_page(self, url: str, retries: int = 0) -> Optional[BeautifulSoup]:
        """
        Fetch and parse a web page
        
        Args:
            url: URL to fetch
            retries: Current retry count
            
        Returns:
            BeautifulSoup object or None on failure
        """
        try:
            logger.info(f"Fetching: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # Respectful scraping delay
            time.sleep(self.delay)
            
            return BeautifulSoup(response.content, 'lxml')
            
        except requests.RequestException as e:
            logger.error(f"Error fetching {url}: {e}")
            
            if retries < self.max_retries:
                logger.info(f"Retrying... ({retries + 1}/{self.max_retries})")
                time.sleep(self.delay * 2)  # Longer delay on retry
                return self.fetch_page(url, retries + 1)
            
            return None
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text
        
        Args:
            text: Raw text
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Remove special characters but keep basic punctuation
        text = text.strip()
        
        return text
    
    def extract_date(self, date_str: str) -> Optional[str]:
        """
        Extract and normalize date from string
        
        Args:
            date_str: Raw date string
            
        Returns:
            Normalized date string or None
        """
        if not date_str:
            return None
        
        # Clean the date string
        date_str = self.clean_text(date_str)
        
        # Return as-is for now (can add date parsing logic later)
        return date_str
    
    @abstractmethod
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape data from the website
        
        Returns:
            List of scraped documents
        """
        pass
    
    def close(self):
        """Close the session"""
        self.session.close()
