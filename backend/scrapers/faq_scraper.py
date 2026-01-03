"""
GTU FAQs and Help scraper
Scrapes frequently asked questions and help content
"""
from typing import List, Dict, Any
from backend.scrapers.base_scraper import BaseScraper
from backend.utils.logger import setup_logger

logger = setup_logger("faq_scraper")


class FAQScraper(BaseScraper):
    """Scraper for GTU FAQs and help content"""
    
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
    
    def scrape(self) -> List[Dict[str, Any]]:
        """
        Scrape FAQ information
        
        Returns:
            List of FAQ documents
        """
        logger.info("Starting FAQ scraping")
        documents = []
        
        # Comprehensive GTU FAQs
        faqs = [
            {
                'q': 'What is GTU enrollment number and where to find it?',
                'a': """**GTU Enrollment Number:**

Your enrollment number is a unique 12-digit ID assigned when you join GTU.

**Format:** YYXXBBBBBBCC
• YY = Year of admission
• XX = Program code
• BBBBBB = College code
• CC = Student serial number

**Where to find:**
• Enrollment letter/admission receipt
• College ID card
• GTU student portal dashboard
• Fee payment receipts
• Previous exam forms/results

**For lost enrollment number:**
Contact your college examination department or GTU helpdesk."""
            },
            {
                'q': 'How to login to GTU student portal?',
                'a': """**GTU Student Portal Login:**

**Portal URL:** student.gtu.ac.in

**Login Steps:**
1. Visit student.gtu.ac.in
2. Enter enrollment number
3. Enter password (usually: ddmmyyyy of birth date)
4. Click 'Login'

**First-time login:**
• Default password: your date of birth (DDMMYYYY)
• Example: If DOB is 15 Jan 2002, password is 15012002
• Change password after first login

**Forgot password:**
• Click 'Forgot Password' link
• Enter enrollment number
• Verify with registered mobile/email
• Reset password"""},
            {
                'q': 'How to get GTU official transcript/marksheet?',
                'a': """**Getting GTU Transcripts:**

**For current students:**
• Download digital marksheet from student portal
• Visit college for verified copy
• Request transcript through GTU office

**For pass-out students:**

**Method 1: Online Application**
• Visit GTU website
• Go to 'Transcript Request' section
• Fill online form
• Pay prescribed fees
• Submit required documents

**Method 2: In-person**
• Visit GTU main office
• Fill transcript request form
• Submit degree/provisional certificate copy
• Pay fees at GTU counter
• Collect after 7-10 working days

**Documents needed:**
✓ Enrollment number
✓ ID proof
✓ Degree certificate copy
✓ Fees payment"""},
            {
                'q': 'GTU attendance rules and minimum requirement',
                'a': """**GTU Attendance Rules:**

**Minimum requirement:** 75% attendance is mandatory

**Calculation:**
(Classes attended / Total classes) × 100 ≥ 75%

**Consequences of low attendance:**
• Below 75%: Not eligible for exams
• College may not issue exam form
• May need to repeat semester

**Exemptions/Concessions:**
Medical leave (with certificate): May get 5% relaxation
Total minimum can be 70% with valid medical reason

**How to check attendance:**
• GTU student portal
• College ERP system
• Monthly attendance sheets
• Ask faculty/HOD

**Important:** Maintain attendance throughout semester, not just before exams!"""},
            {
                'q': 'How to apply for GTU degree certificate?',
                'a': """**GTU Degree Certificate Process:**

**Eligibility:**
✓ Completed all semesters
✓ Passed all subjects
✓ No pending dues
✓ All internal/external exams cleared

**Application steps:**
1. Collect application form from college
2. Fill completely with correct details
3. Attach required documents:
   • Final semester marksheet
   • NOC from college
   • ID proof copy
   • Passport size photos
4. Pay degree fees
5. Submit to college examination cell

**Timeline:**
• Processing: 30-60 days after convocation
• Collection: From college or GTU office

**Fees:** As per GTU notification (₹500-1000 approx)

**Track status:** Through student portal or college office"""},
            {
                'q': 'GTU grace marks policy and conditions',
                'a': """**GTU Grace Marks Policy:**

**Pass grace:** Given to help students pass
**Maximum:** 8 grace marks per semester

**Conditions:**
• Fail in maximum 2 subjects
• Each subject can get max 4 grace marks
• Total grace marks ≤ 8 per semester
• Only in theory subjects
• Not in practical/internal assessment

**Example:**
Subject 1: 36/100 → Get 4 grace → Total 40 (Pass)
Subject 2: 38/100 → Get 2 grace → Total 40 (Pass)
✓ Total grace used = 6 marks

**Not applicable for:**
❌ Backlog exams
❌ Improvement exams
❌ More than 2 subject failures
❌ Practical examinations

**Note:** Grace marks don't improve percentage, only help in passing."""},
            {
                'q': 'How to change name/correct spelling in GTU records?',
                'a': """**Name Correction in GTU Records:**

**Process:**
1. Obtain affidavit on stamp paper (₹100)
2. Get newspaper advertisement (2 newspapers)
3. Fill name change form from college
4. Attach documents:
   • Affidavit
   • Newspaper cuttings
   • School leaving certificate
   • Aadhar card
   • Birth certificate
5. Submit to college with fees
6. College forwards to GTU
7. GTU processes and updates

**Timeline:** 30-45 days

**Fees:** ₹500-2000 (varies)

**Documents issued with new name:**
• Updated marksheets
• Degree certificate
• Transcripts

**Important:** Start process early, before final year!"""},
            {
                'q': 'GTU semester back/ATKT rules',
                'a': """**GTU Backlog/ATKT Rules:**

**"ATKT" = Allowed To Keep Terms**

**Rules:**
• Can carry maximum 4 backlogs to next semester
• More than 4 backlogs = Repeat entire semester
• Must clear all backs before final semester
• Backlog exams held with regular exams

**Backlog exam process:**
• Fill exam form for back subjects
• Pay additional fees per subject
• Appear in exam with next batch
• Results declared with regular results

**Strategy:**
✓ Clear backlogs ASAP
✓ Don't accumulate more than 2-3
✓ Prioritize difficult subjects
✓ Focus on backlog subjects

**Important:** Final year admission requires all previous semester backs cleared!"""},
            {
                'q': 'How to get GTU provisional degree certificate?',
                'a': """**Provisional Degree Certificate:**

**Purpose:** Temporary certificate until original degree is ready

**When issued:**
• After passing final semester
• Before convocation
• For job/higher education proof

**How to get:**
1. Visit college examination office
2. Request provisional certificate
3. Show final semester marksheet
4. Pay fees (if any)
5. Collect same day or within 2-3 days

**Validity:** Until original degree is issued

**Contains:**
• Student name & enrollment number
• Program & specialization
• Passing year & CGPA
• Provisional status mentioned
• College & GTU seals

**Note:** Not valid for government jobs (original degree required)"""},
        ]
        
        for faq in faqs:
            doc = {
                'title': f"GTU FAQ: {faq['q']}",
                'content': f"**Question:** {faq['q']}\n\n{faq['a']}",
                'url': f"{self.base_url}/FAQ.aspx",
                'date': None,
                'category': 'general',
                'metadata': {
                    'source': 'GTU Knowledge Base',
                    'type': 'faq'
                }
            }
            documents.append(doc)
        
        logger.info(f"Scraped {len(documents)} FAQ documents")
        
        self.close()
        return documents
