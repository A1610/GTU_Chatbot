"""
GTU Examination Information scraper
Scrapes exam schedules, rules, regulations, and procedures
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("examination_scraper")


class ExaminationScraper(BaseScraper):
    """Scraper for GTU examination information"""
    
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
        self.exam_pages = [
            ("Examination.aspx", "Examination Info"),
            ("ExamSchedule.aspx", "Exam Schedule"),
            ("ExamNotification.aspx", "Exam Notifications"),
        ]
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape examination information
        
        Returns:
            List of examination documents
        """
        logger.info("Starting examination information scraping")
        documents = []
        
        # Scrape each exam page
        for page_path, page_title in self.exam_pages:
            try:
                url = f"{self.base_url}/{page_path}"
                logger.info(f"Scraping {page_title}: {url}")
                
                soup = self.fetch_page(url)
                if not soup:
                    logger.warning(f"Failed to fetch {page_title}")
                    continue
                
                # Extract comprehensive content
                for heading_tag in ['h1', 'h2', 'h3']:
                    headings = soup.find_all(heading_tag)
                    
                    for heading in headings:
                        heading_text = self.clean_text(heading.get_text())
                        if not heading_text or len(heading_text) < 5:
                            continue
                        
                        content_parts = [heading_text]
                        next_elem = heading.find_next_sibling()
                        
                        while next_elem and next_elem.name not in ['h1', 'h2', 'h3']:
                            if next_elem.name in ['p', 'ul', 'ol', 'table']:
                                text = self.clean_text(next_elem.get_text())
                                if text and len(text) > 15:
                                    content_parts.append(text)
                            next_elem = next_elem.find_next_sibling()
                        
                        if len(content_parts) > 1:
                            doc = {
                                'title': f"GTU Exam: {heading_text}",
                                'content': "\n\n".join(content_parts),
                                'url': url,
                                'date': None,
                                'category': 'examination',
                                'metadata': {
                                    'source': 'GTU Examination Section',
                                    'type': 'examination_information',
                                    'page': page_title
                                }
                            }
                            documents.append(doc)
                
            except Exception as e:
                logger.error(f"Error scraping {page_title}: {e}")
        
        # Add comprehensive exam FAQs
        exam_faqs = [
            {
                'title': 'GTU Exam: How to apply for exams',
                'content': """**How to apply for GTU exams:**

• Log in to GTU student portal (student.gtu.ac.in)
• Navigate to examination section
• Fill exam application form
• Select subjects for examination
• Pay examination fees online
• Submit application before deadline
• Download exam form acknowledgment

**Important:** Late applications may attract penalty fees.""",
                'url': f"{self.base_url}/Examination.aspx",
                'category': 'examination'
            },
            {
                'title': 'GTU Exam: Re-evaluation and Re-checking process',
                'content': """**Re-evaluation process:**

✓ Apply within 7 days of result declaration
✓ Pay re-evaluation fees per subject
✓ Submit application through student portal
✓ Results declared within 30 days

**Re-checking process:**

• Check answer sheet for evaluation errors
• Apply for rechecking if needed
• Separate fees for rechecking
• Decision is final after rechecking""",
                'url': f"{self.base_url}/Examination.aspx",
                'category': 'examination'
            },
            {
                'title': 'GTU Exam: Rules and Regulations',
                'content': """**GTU Examination Rules:**

**Eligibility:**
• Minimum 75% attendance required
• All internal assessments must be completed
• Exam fees must be paid

**During Examination:**
✓ Reach exam center 30 minutes before
✓ Bring admit card and ID proof
✓ Electronic devices strictly prohibited
✓ Follow invigilator instructions

**Prohibited:**
❌ Use of mobile phones
❌ Copying or unfair means
❌ Discussion during exam
❌ Leaving exam hall without permission

**Consequences of malpractice:**
• Cancellation of exam
• Debarment from future exams
• Disciplinary action""",
                'url': f"{self.base_url}/Examination.aspx",
                'category': 'examination'
            },
            {
                'title': 'GTU Exam: Result declaration timeline',
                'content': """**GTU Result Timeline:**

• Results typically declared within 45 days of exams
• Check results at: gturesults.in
• Also available on GTU student portal

**Steps to check results:**
1. Visit gturesults.in
2. Enter enrollment number
3. Select semester/exam
4. Click 'Show Result'
5. Download result PDF

**Result components:**
• Subject-wise marks
• CGPA/SPI calculation
• Pass/Fail status
• Grade distribution""",
                'url': "https://www.gturesults.in",
                'category': 'examination'
            },
        ]
        
        for faq in exam_faqs:
            doc = {
                'title': faq['title'],
                'content': faq['content'],
                'url': faq['url'],
                'date': None,
                'category': faq['category'],
                'metadata': {
                    'source': 'GTU Knowledge Base',
                    'type': 'examination_faq'
                }
            }
            documents.append(doc)
        
        logger.info(f"Scraped {len(documents)} examination documents")
        
        self.close()
        return documents
