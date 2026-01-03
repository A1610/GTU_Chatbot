"""
Web scraping scheduler for automated data updates
"""
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from typing import Dict, Any
from backend.scrapers.notification_scraper import NotificationScraper
from backend.scrapers.result_scraper import ResultScraper
from backend.scrapers.admission_scraper import AdmissionScraper
from backend.scrapers.gtu_info_scraper import GTUInfoScraper
from backend.scrapers.examination_scraper import ExaminationScraper
from backend.scrapers.syllabus_scraper import SyllabusScraper
from backend.scrapers.faq_scraper import FAQScraper
from backend.services.chunking_service import ChunkingService
from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger
from backend.config import settings

logger = setup_logger("scheduler")


class ScrapingScheduler:
    """Scheduler for automated web scraping"""
    
    def __init__(self):
        """Initialize scheduler"""
        self.scheduler = BackgroundScheduler()
        self.vector_db = get_vector_db_service()
        self.chunking_service = ChunkingService()
        self.last_scrape_status = {
            'timestamp': None,
            'documents_scraped': 0,
            'errors': []
        }
        logger.info("Scraping scheduler initialized")
    
    def scrape_and_index(self) -> Dict[str, Any]:
        """
        Run all scrapers and index documents
        
        Returns:
            Scraping status dictionary
        """
        logger.info("Starting scheduled scraping job")
        
        all_documents = []
        errors = []
        
        # Define all scrapers
        scrapers = [
            ("GTU Information", GTUInfoScraper),
            ("Examination", ExaminationScraper),
            ("Syllabus", SyllabusScraper),
            ("FAQs", FAQScraper),
            ("Notifications", NotificationScraper),
            ("Results", ResultScraper),
            ("Admissions", AdmissionScraper),
        ]
        
        # Run each scraper
        for scraper_name, ScraperClass in scrapers:
            logger.info(f"Scraping {scraper_name}...")
            try:
                scraper = ScraperClass()
                documents = scraper.scrape()
                all_documents.extend(documents)
                logger.info(f"Scraped {len(documents)} {scraper_name} documents")
            except Exception as e:
                error_msg = f"{scraper_name} scraping failed: {e}"
                logger.error(error_msg)
                errors.append(error_msg)
        
        # Chunk and index documents
        if all_documents:
            logger.info(f"Chunking {len(all_documents)} documents...")
            chunks = self.chunking_service.chunk_documents(all_documents)
            
            # Group chunks by category
            chunks_by_category = {}
            for chunk in chunks:
                category = chunk['metadata'].get('category', 'general')
                if category not in chunks_by_category:
                    chunks_by_category[category] = []
                chunks_by_category[category].append(chunk)
            
            # Index by category
            for category, cat_chunks in chunks_by_category.items():
                logger.info(f"Indexing {len(cat_chunks)} chunks for category: {category}")
                self.vector_db.add_documents(cat_chunks, category)
        
        # Update status
        self.last_scrape_status = {
            'timestamp': datetime.now(),
            'documents_scraped': len(all_documents),
            'chunks_created': len(chunks) if all_documents else 0,
            'errors': errors
        }
        
        logger.info(f"Scraping complete. Total documents: {len(all_documents)}")
        return self.last_scrape_status
    
    def start(self):
        """Start the scheduler"""
        # Add job with cron schedule
        self.scheduler.add_job(
            self.scrape_and_index,
            'cron',
            hour=2,  # Run at 2 AM
            minute=0,
            id='scraping_job',
            replace_existing=True
        )
        
        self.scheduler.start()
        logger.info(f"Scheduler started. Will run daily at 2:00 AM")
    
    def stop(self):
        """Stop the scheduler"""
        self.scheduler.shutdown()
        logger.info("Scheduler stopped")
    
    def get_status(self) -> Dict[str, Any]:
        """Get last scrape status"""
        return self.last_scrape_status
    
    def trigger_manual_scrape(self) -> Dict[str, Any]:
        """Manually trigger scraping"""
        logger.info("Manual scrape triggered")
        return self.scrape_and_index()


# Global scheduler instance
_scheduler = None


def get_scheduler() -> ScrapingScheduler:
    """Get scheduler instance"""
    global _scheduler
    if _scheduler is None:
        _scheduler = ScrapingScheduler()
    return _scheduler
