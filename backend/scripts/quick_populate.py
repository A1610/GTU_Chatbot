"""
Quick scraper to populate database with essential GTU information
"""
import sys
from pathlib import Path

backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger

logger = setup_logger("quick_populate")

def populate_database():
    """Populate database with essential GTU information"""
    
    print("=" * 60)
    print("      POPULATING DATABASE WITH GTU INFORMATION")
    print("=" * 60)
    print()
    
    vector_db = get_vector_db_service()
    
    # Essential GTU documents with current information
    documents = [
        {
            'text': """Gujarat Technological University (GTU) Vice Chancellor Information:
Current Vice Chancellor: Prof. (Dr.) Navin Sheth
Appointed: 2019
GTU is a state university established in 2007 in Ahmedabad, Gujarat.
Main Campus: Vishwakarma Government Engineering College Road, Chandkheda, Ahmedabad
Contact: 079-23267521/570
Email: registrar@gtu.edu.in
Website: www.gtu.ac.in""",
            'metadata': {
                'title': 'GTU Vice Chancellor and Basic Information',
                'url': 'https://www.gtu.ac.in',
                'category': 'general',
                'type': 'university_info'
            }
        },
        {
            'text': """How to check GTU exam results:
Step 1: Visit gturesults.in
Step 2: Select your program (B.Tech, MBA, etc.)
Step 3: Select semester
Step 4: Enter enrollment number
Step 5: Click 'Show Result'
Results are typically available within 45 days of exam completion.
For queries, contact GTU exam section: exam@gtu.edu.in""",
            'metadata': {
                'title': 'GTU Result Checking Process',
                'url': 'https://www.gturesults.in',
                'category': 'results',
                'type': 'procedure'
            }
        },
        {
            'text': """GTU B.Tech Admission Process:
Eligibility: Pass 12th with Physics, Mathematics and minimum 45% (40% for reserved)
Entrance Exam: GUJCET or JEE Main
Process:
→ Qualify entrance exam
→ Register for ACPC counseling
→ Fill college preferences
→ Attend counseling rounds
→ Document verification
→ Fee payment and admission confirmation
Key Dates: Usually May-June for counseling
Contact: ACPC helpline for counseling queries""",
            'metadata': {
                'title': 'GTU B.Tech Admission Process',
                'url': 'https://www.gtu.ac.in',
                'category': 'admissions',
                'type': 'admission_procedure'
            }
        },
        {
            'text': """GTU Student Portal Access:
Portal URL: student.gtu.ac.in
Login: Use enrollment number and password
Features:
• View academic records
• Download hall tickets
• Apply for transcripts/certificates
• Access exam schedules
• View notifications
• Update personal information
Forgot Password: Use forgot password option or contact college office""",
            'metadata': {
                'title': 'GTU Student Portal Guide',
                'url': 'https://student.gtu.ac.in',
                'category': 'general',
                'type': 'portal_guide'
            }
        },
        {
            'text': """GTU Programs Offered:
Undergraduate: B.Tech (Engineering), B.Pharm (Pharmacy), BCA, B.Arch
Postgraduate: M.Tech, MBA, MCA, M.Pharm
Doctoral: Ph.D. in Engineering, Science, Management, Pharmacy
Affiliated Colleges: 250+ colleges
Total Students: 5+ lakh across Gujarat
Accreditation: NAAC accredited, UGC recognized""",
            'metadata': {
                'title': 'GTU Programs and Courses',
                'url': 'https://www.gtu.ac.in',
                'category': 'general',
                'type': 'programs'
            }
        },
        {
            'text': """GTU Contact Information:
Address: Gujarat Technological University, 
Nr. Vishwakarma Government Engineering College,
Visat-Gandhinagar Highway, Chandkheda,
Ahmedabad – 382424, Gujarat

Phone: 079-23267521, 079-23267570
Email: registrar@gtu.edu.in
Exam Section: exam@gtu.edu.in
Student Helpdesk: Available through student portal
Website: www.gtu.ac.in""",
            'metadata': {
                'title': 'GTU Contact Details',
                'url': 'https://www.gtu.ac.in/Contact.aspx',
                'category': 'general',
                'type': 'contact'
            }
        }
    ]
    
    # Add documents to vector database
    print("📦 Adding documents to database...")
    
    try:
        for doc in documents:
            category = doc['metadata']['category']
            vector_db.add_documents([doc], category)
            print(f"   ✅ Added: {doc['metadata']['title']}")
        
        print()
        print("=" * 60)
        print("          DATABASE POPULATED SUCCESSFULLY!")
        print("=" * 60)
        print()
        print(f"✅ Total documents added: {len(documents)}")
        
        # Show stats
        stats = vector_db.get_stats()
        print()
        print("📊 Database Statistics:")
        for collection, count in stats['collections'].items():
            print(f"   {collection}: {count} documents")
        print(f"   Total: {stats['total_documents']} documents")
        print()
        print("🎉 Your chatbot now has up-to-date GTU information!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        logger.error(f"Error populating database: {e}")
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    populate_database()
