"""
GTU Notifications scraper
Scrapes circulars and notifications from GTU website
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("notification_scraper")


class NotificationScraper(BaseScraper):
    """Scraper for GTU notifications and circulars"""
    
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
        self.circular_url = f"{self.base_url}/Circular.aspx"
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape GTU notifications
        
        Returns:
            List of notification documents
        """
        logger.info("Starting GTU notifications scraping")
        notifications = []
        
        try:
            soup = self.fetch_page(self.circular_url)
            if not soup:
                logger.error("Failed to fetch notifications page")
                return notifications
            
            # Find notification table (adjust selectors based on actual website structure)
            # This is a generic example - may need adjustment based on actual GTU website HTML
            
            # Try to find common table or list structures
            tables = soup.find_all('table')
            
            for table in tables:
                rows = table.find_all('tr')
                
                for row in rows[1:]:  # Skip header row
                    cols = row.find_all(['td', 'th'])
                    
                    if len(cols) >= 2:
                        # Extract notification details
                        title_elem = cols[0] if len(cols) > 0 else None
                        date_elem = cols[1] if len(cols) > 1 else None
                        
                        # Find link
                        link_elem = row.find('a')
                        
                        if title_elem:
                            title = self.clean_text(title_elem.get_text())
                            date = self.extract_date(date_elem.get_text()) if date_elem else None
                            link = link_elem['href'] if link_elem and link_elem.has_attr('href') else ""
                            
                            # Make link absolute
                            if link and not link.startswith('http'):
                                link = f"{self.base_url}/{link.lstrip('/')}"
                            
                            if title:
                                notification = {
                                    'title': title,
                                    'content': f"Notification: {title}",
                                    'url': link,
                                    'date': date,
                                    'category': 'notification',
                                    'metadata': {
                                        'source': 'GTU Circulars',
                                        'type': 'official_notification'
                                    }
                                }
                                notifications.append(notification)
            
            # Also check for list-based structures
            lists = soup.find_all(['ul', 'ol'])
            for lst in lists:
                items = lst.find_all('li')
                
                for item in items:
                    link = item.find('a')
                    if link:
                        title = self.clean_text(link.get_text())
                        url = link['href'] if link.has_attr('href') else ""
                        
                        if url and not url.startswith('http'):
                            url = f"{self.base_url}/{url.lstrip('/')}"
                        
                        if title and len(title) > 10:  # Filter out short/invalid titles
                            notification = {
                                'title': title,
                                'content': f"Notification: {title}",
                                'url': url,
                                'date': None,
                                'category': 'notification',
                                'metadata': {
                                    'source': 'GTU Circulars',
                                    'type': 'official_notification'
                                }
                            }
                            notifications.append(notification)
            
            logger.info(f"Scraped {len(notifications)} notifications")
            
        except Exception as e:
            logger.error(f"Error during notification scraping: {e}")
        
        finally:
            self.close()
        
        return notifications
