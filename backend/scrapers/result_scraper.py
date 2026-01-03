"""
GTU Results and Exam Information scraper
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("result_scraper")


class ResultScraper(BaseScraper):
    """Scraper for GTU exam results and schedules"""
    
    def __init__(self):
        super().__init__("https://www.gturesults.in")
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape GTU result information
        
        Returns:
            List of result-related documents
        """
        logger.info("Starting GTU results scraping")
        results = []
        
        try:
            soup = self.fetch_page(self.base_url)
            if not soup:
                logger.error("Failed to fetch results page")
                return results
            
            # Look for result announcements and links
            links = soup.find_all('a', href=True)
            
            for link in links:
                text = self.clean_text(link.get_text())
                href = link['href']
                
                # Filter for result-related links
                result_keywords = ['result', 'exam', 'schedule', 'declaration', 'announcement']
                
                if any(keyword in text.lower() for keyword in result_keywords) and len(text) > 10:
                    # Make URL absolute
                    if not href.startswith('http'):
                        href = f"{self.base_url}/{href.lstrip('/')}"
                    
                    result_doc = {
                        'title': text,
                        'content': f"Result Information: {text}",
                        'url': href,
                        'date': None,
                        'category': 'result',
                        'metadata': {
                            'source': 'GTU Results Portal',
                            'type': 'result_information'
                        }
                    }
                    results.append(result_doc)
            
            # Look for tables with result schedules
            tables = soup.find_all('table')
            
            for table in tables:
                rows = table.find_all('tr')
                
                for row in rows[1:]:  # Skip header
                    cols = row.find_all(['td', 'th'])
                    
                    if len(cols) >= 2:
                        content_parts = [self.clean_text(col.get_text()) for col in cols]
                        content = " | ".join(filter(None, content_parts))
                        
                        if content and len(content) > 20:
                            result_doc = {
                                'title': f"Exam Schedule: {content[:100]}",
                                'content': content,
                                'url': self.base_url,
                                'date': None,
                                'category': 'result',
                                'metadata': {
                                    'source': 'GTU Results Portal',
                                    'type': 'exam_schedule'
                                }
                            }
                            results.append(result_doc)
            
            logger.info(f"Scraped {len(results)} result documents")
            
        except Exception as e:
            logger.error(f"Error during result scraping: {e}")
        
        finally:
            self.close()
        
        return results
