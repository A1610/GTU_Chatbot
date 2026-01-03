"""
General GTU Information scraper
Scrapes comprehensive information about GTU including about, contact, history, facilities, etc.
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("gtu_info_scraper")


class GTUInfoScraper(BaseScraper):
    """Scraper for general GTU information"""
    
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
        self.pages_to_scrape = [
            ("", "Homepage"),
            ("About.aspx", "About GTU"),
            ("Contact.aspx", "Contact Information"),
            ("Vision.aspx", "Vision & Mission"),
            ("NAAC.aspx", "Accreditation"),
            ("Governance.aspx", "Governance"),
            ("Campus.aspx", "Campus Facilities"),
        ]
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape general GTU information
        
        Returns:
            List of information documents
        """
        logger.info("Starting general GTU information scraping")
        documents = []
        
        for page_path, page_title in self.pages_to_scrape:
            try:
                url = f"{self.base_url}/{page_path}" if page_path else self.base_url
                logger.info(f"Scraping {page_title}: {url}")
                
                soup = self.fetch_page(url)
                if not soup:
                    logger.warning(f"Failed to fetch {page_title}")
                    continue
                
                # Extract main content areas
                content_parts = []
                
                # Extract from headings and their following content
                for heading_tag in ['h1', 'h2', 'h3', 'h4']:
                    headings = soup.find_all(heading_tag)
                    
                    for heading in headings:
                        heading_text = self.clean_text(heading.get_text())
                        if not heading_text or len(heading_text) < 5:
                            continue
                        
                        # Get content after heading
                        content_elements = []
                        next_elem = heading.find_next_sibling()
                        
                        # Collect content until next heading
                        while next_elem and next_elem.name not in ['h1', 'h2', 'h3', 'h4']:
                            if next_elem.name in ['p', 'div', 'ul', 'ol', 'table']:
                                text = self.clean_text(next_elem.get_text())
                                if text and len(text) > 20:
                                    content_elements.append(text)
                            next_elem = next_elem.find_next_sibling()
                        
                        if content_elements:
                            full_content = f"{heading_text}\n\n" + "\n".join(content_elements)
                            
                            doc = {
                                'title': f"{page_title}: {heading_text}",
                                'content': full_content,
                                'url': url,
                                'date': None,
                                'category': 'general',
                                'metadata': {
                                    'source': 'GTU Official Website',
                                    'type': 'general_information',
                                    'page': page_title,
                                    'section': heading_text
                                }
                            }
                            documents.append(doc)
                
                # Extract from main content div
                main_content = soup.find(['div', 'main', 'article'], class_=lambda x: x and ('content' in x.lower() or 'main' in x.lower()))
                
                if main_content:
                    paragraphs = main_content.find_all('p')
                    
                    combined_text = []
                    for p in paragraphs:
                        text = self.clean_text(p.get_text())
                        if text and len(text) > 50:
                            combined_text.append(text)
                    
                    if combined_text:
                        content = "\n\n".join(combined_text)
                        
                        doc = {
                            'title': f"GTU Information: {page_title}",
                            'content': content,
                            'url': url,
                            'date': None,
                            'category': 'general',
                            'metadata': {
                                'source': 'GTU Official Website',
                                'type': 'page_content',
                                'page': page_title
                            }
                        }
                        documents.append(doc)
                
                # Extract contact information specifically
                if 'Contact' in page_title:
                    contact_info = []
                    
                    # Look for email addresses
                    import re
                    emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', str(soup))
                    if emails:
                        contact_info.append(f"Email addresses: {', '.join(set(emails))}")
                    
                    # Look for phone numbers
                    phones = re.findall(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b|\b\d{4,}\b', str(soup))
                    if phones:
                        contact_info.append(f"Contact numbers: {', '.join(set(phones[:5]))}")
                    
                    # Look for addresses
                    address_elem = soup.find(text=re.compile(r'address|location|campus', re.I))
                    if address_elem:
                        parent = address_elem.find_parent(['p', 'div'])
                        if parent:
                            address = self.clean_text(parent.get_text())
                            if address:
                                contact_info.append(f"Address: {address}")
                    
                    if contact_info:
                        doc = {
                            'title': 'GTU Contact Information',
                            'content': "\n".join(contact_info),
                            'url': url,
                            'date': None,
                            'category': 'general',
                            'metadata': {
                                'source': 'GTU Official Website',
                                'type': 'contact_information'
                            }
                        }
                        documents.append(doc)
                
            except Exception as e:
                logger.error(f"Error scraping {page_title}: {e}")
                continue
        
        # Add essential GTU facts
        essential_info = {
            'title': 'Gujarat Technological University - Essential Information',
            'content': """Gujarat Technological University (GTU) is a state university in Gujarat, India.

**Establishment:** GTU was established in 2007 under Gujarat Act No. 20 of 2007.

**Location:** Main campus in Ahmedabad, Gujarat

**Type:** State Technical University

**Coverage:** Over 5 lakh students across 250+ affiliated colleges

**Programs Offered:**
• Engineering (B.Tech, M.Tech)
• Pharmacy (B.Pharm, M.Pharm, Pharm.D)
• Management (MBA, MCA)
• Applied Sciences

**Accreditation:** NAAC accredited university

**Official Website:** www.gtu.ac.in

**Student Portal:** student.gtu.ac.in

**Results Portal:** gturesults.in""",
            'url': self.base_url,
            'date': None,
            'category': 'general',
            'metadata': {
                'source': 'GTU Knowledge Base',
                'type': 'essential_facts'
            }
        }
        documents.append(essential_info)
        
        logger.info(f"Scraped {len(documents)} general information documents")
        
        self.close()
        return documents
