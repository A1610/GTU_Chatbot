"""
GTU Syllabus and Curriculum scraper
Scrapes syllabus information for all programs
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("syllabus_scraper")


class SyllabusScraper(BaseScraper):
    """Scraper for GTU syllabus and curriculum"""
    
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape syllabus information
        
        Returns:
            List of syllabus documents
        """
        logger.info("Starting syllabus scraping")
        documents = []
        
        try:
            # Scrape main syllabus page
            url = f"{self.base_url}/Syllabus.aspx"
            soup = self.fetch_page(url)
            
            if soup:
                # Extract syllabus links and information
                links = soup.find_all('a', href=True)
                
                syllabus_keywords = ['syllabus', 'curriculum', 'course', 'subject', 'semester']
                
                for link in links:
                    text = self.clean_text(link.get_text())
                    href = link['href']
                    
                    if any(keyword in text.lower() for keyword in syllabus_keywords) and len(text) > 10:
                        if not href.startswith('http'):
                            href = f"{self.base_url}/{href.lstrip('/')}"
                        
                        doc = {
                            'title': f"GTU Syllabus: {text}",
                            'content': f"Syllabus information for: {text}. Access the detailed syllabus at the provided link.",
                            'url': href,
                            'date': None,
                            'category': 'syllabus',
                            'metadata': {
                                'source': 'GTU Syllabus Section',
                                'type': 'syllabus_link'
                            }
                        }
                        documents.append(doc)
        
        except Exception as e:
            logger.error(f"Error scraping syllabus page: {e}")
        
        # Add comprehensive syllabus FAQs
        syllabus_info = [
            {
                'title': 'GTU Syllabus: How to access and download',
                'content': """**How to access GTU Syllabus:**

**Method 1: GTU Website**
• Visit www.gtu.ac.in
• Go to 'Syllabus' section
• Select your program (B.Tech/M.Tech/MBA/etc.)
• Choose semester
• Download PDF

**Method 2: Student Portal**
• Login to student.gtu.ac.in
• Navigate to Academic section
• View semester-wise syllabus
• Download in PDF format

**Syllabus contains:**
✓ Subject codes and names
✓ Teaching scheme (L-T-P hours)
✓ Examination scheme (marks distribution)
✓ Course outcomes
✓ Unit-wise topics
✓ Reference books
✓ Evaluation criteria""",
                'category': 'syllabus'
            },
            {
                'title': 'GTU Syllabus: Credit system explained',
                'content': """**GTU Credit System:**

**Credit calculation:**
• 1 hour lecture = 1 credit
• 1 hour tutorial = 1 credit
• 2 hours practical = 1 credit

**Example:** Subject with 3-0-2 scheme:
• 3 hours lecture = 3 credits
• 0 tutorial = 0 credits
• 2 hours practical = 1 credit
• **Total = 4 credits**

**Minimum credits required:**
• B.Tech (4 years): 160-180 credits
• M.Tech (2 years): 66-72 credits
• MBA (2 years): 68-74 credits

**CGPA calculation:**
CGPA = (Sum of Credit Points) / (Total Credits)""",
                'category': 'syllabus'
            },
            {
                'title': 'GTU Programs: B.Tech branches and specializations',
                'content': """**B.Tech Programs at GTU:**

**Core Engineering:**
• Computer Engineering
• Information Technology
• Electronics & Communication
• Electrical Engineering
• Mechanical Engineering
• Civil Engineering
• Chemical Engineering

**Specialized Branches:**
• Automobile Engineering
• Biomedical Engineering
• Instrumentation & Control
• Production Engineering
• Textile Engineering
• Rubber Technology

**Duration:** 4 years (8 semesters)
**Eligibility:** 12th with Physics, Chemistry/Maths, and GUJCET/JEE Main""",
                'category': 'syllabus'
            },
            {
                'title': 'GTU Programs: Other degree programs',
                'content': """**GTU Program Offerings:**

**Pharmacy:**
• B.Pharm (4 years)
• M.Pharm (2 years)
• Pharm.D (6 years)

**Management:**
• MBA (2 years)
• MCA (3 years)

**Post-Graduate Engineering:**
• M.Tech (various specializations)
• M.E. (Master of Engineering)

**Applied Sciences:**
• M.Sc. (IT, Computer Science)

**Research Programs:**
• Ph.D. in Engineering
• Ph.D. in Management
• Ph.D. in Pharmacy""",
                'category': 'syllabus'
            },
        ]
        
        for info in syllabus_info:
            doc = {
                'title': info['title'],
                'content': info['content'],
                'url': f"{self.base_url}/Syllabus.aspx",
                'date': None,
                'category': info['category'],
                'metadata': {
                    'source': 'GTU Knowledge Base',
                    'type': 'syllabus_information'
                }
            }
            documents.append(doc)
        
        logger.info(f"Scraped {len(documents)} syllabus documents")
        
        self.close()
        return documents
