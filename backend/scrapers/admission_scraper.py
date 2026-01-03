"""
GTU Admission Information scraper
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("admission_scraper")


class AdmissionScraper(BaseScraper):
    """Scraper for GTU admission information"""
    
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
        self.admission_url = f"{self.base_url}/Student.aspx"
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape GTU admission information
        
        Returns:
            List of admission-related documents
        """
        logger.info("Starting GTU admission information scraping")
        admissions = []
        
        try:
            # Scrape main admission page
            soup = self.fetch_page(self.admission_url)
            if not soup:
                logger.warning("Failed to fetch admission page, trying homepage")
                soup = self.fetch_page(self.base_url)
            
            if not soup:
                logger.error("Failed to fetch any page")
                return admissions
            
            # Find admission-related links
            links = soup.find_all('a', href=True)
            
            admission_keywords = [
                'admission', 'eligibility', 'entrance', 'application',
                'gujcet', 'jee', 'gate', 'fees', 'program', 'course'
            ]
            
            for link in links:
                text = self.clean_text(link.get_text())
                href = link['href']
                
                if any(keyword in text.lower() for keyword in admission_keywords) and len(text) > 10:
                    # Make URL absolute
                    if not href.startswith('http'):
                        href = f"{self.base_url}/{href.lstrip('/')}"
                    
                    admission_doc = {
                        'title': text,
                        'content': f"Admission Information: {text}",
                        'url': href,
                        'date': None,
                        'category': 'admission',
                        'metadata': {
                            'source': 'GTU Official Website',
                            'type': 'admission_information'
                        }
                    }
                    admissions.append(admission_doc)
            
            # Look for informational content about programs
            headings = soup.find_all(['h1', 'h2', 'h3', 'h4'])
            
            for heading in headings:
                text = self.clean_text(heading.get_text())
                
                if any(keyword in text.lower() for keyword in admission_keywords):
                    # Get the content after this heading
                    next_elem = heading.find_next(['p', 'div', 'ul'])
                    
                    if next_elem:
                        content = self.clean_text(next_elem.get_text())
                        
                        if content and len(content) > 50:
                            admission_doc = {
                                'title': text,
                                'content': f"{text}: {content}",
                                'url': self.admission_url,
                                'date': None,
                                'category': 'admission',
                                'metadata': {
                                    'source': 'GTU Official Website',
                                    'type': 'program_information'
                                }
                            }
                            admissions.append(admission_doc)
            
            logger.info(f"Scraped {len(admissions)} admission documents")
            
        except Exception as e:
            logger.error(f"Error during admission scraping: {e}")
        
        finally:
            self.close()
        
        return admissions
