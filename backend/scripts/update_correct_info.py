"""
Update database with correct GTU Vice Chancellor information from website
"""
import sys
from pathlib import Path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger

logger = setup_logger("update_vc_info")

def update_vc_info():
    """Update database with correct Vice Chancellor info"""
    
    print("=" * 60)
    print("   UPDATING VICE CHANCELLOR INFORMATION")
    print("=" * 60)
    print()
    
    vector_db = get_vector_db_service()
    
    # First, clear old general collection to remove wrong VC info
    try:
        vector_db.client.delete_collection("general")
        print("✅ Cleared old general collection")
        # Recreate collection
        vector_db.collections['general'] = vector_db.client.get_or_create_collection(
            name='general',
            metadata={'description': 'General GTU information'}
        )
        print("✅ Recreated general collection")
    except Exception as e:
        print(f"Note: {e}")
    
    # Updated documents with CORRECT information from GTU website
    documents = [
        {
            'text': """Gujarat Technological University (GTU) Vice Chancellor:
Current Vice Chancellor: Dr. Rajul Gajjar (Acting)
GTU is a state university established in 2007 in Ahmedabad, Gujarat.
Main Campus: Vishwakarma Government Engineering College Road, Chandkheda, Ahmedabad
Contact: 079-23267521/570
Email: registrar@gtu.edu.in
Website: www.gtu.ac.in
Total Students: 5+ lakh across 250+ affiliated colleges""",
            'metadata': {
                'title': 'GTU Vice Chancellor and University Information',
                'url': 'https://www.gtu.ac.in/page.aspx?p=TheVc',
                'category': 'general',
                'type': 'university_info',
                'updated': '2025-12-29'
            }
        },
        {
            'text': """How to check GTU exam results:
Step 1: Visit gturesults.in
Step 2: Select your program (B.Tech, MBA, MCA, etc.)
Step 3: Select semester
Step 4: Enter enrollment number
Step 5: Click 'Show Result'
Results are typically available within 45 days of exam completion.
For queries, contact GTU exam section: exam@gtu.edu.in""",
            'metadata': {
                'title': 'GTU Result Checking Process',
                'url': 'https://www.gturesults.in',
                'category': 'results',
                'type': 'procedure',
                'updated': '2025-12-29'
            }
        },
        {
            'text': """GTU B.Tech Admission Process 2025:
Eligibility: Pass 12th with Physics, Mathematics and minimum 45% marks (40% for reserved categories)
Entrance Exam: GUJCET or JEE Main
Admission Process:
→ Qualify GUJCET/JEE Main entrance exam
→ Register for ACPC (Admission Committee for Professional Courses) counseling
→ Fill college and branch preferences online
→ Attend counseling rounds
→ Complete document verification
→ Pay fees and confirm admission
Key Dates: Counseling usually starts in May-June
Contact: ACPC helpline for counseling related queries
Website: gujacpc.admissions.nic.in""",
            'metadata': {
                'title': 'GTU B.Tech Admission Process 2025',
                'url': 'https://www.gtu.ac.in',
                'category': 'admissions',
                'type': 'admission_procedure',
                'updated': '2025-12-29'
            }
        },
        {
            'text': """GTU Student Portal Access Guide:
Portal URL: student.gtu.ac.in
Login Credentials: Use enrollment number as username and password
Portal Features:
• View academic records and grades
• Download exam hall tickets
• Apply for transcripts and certificates
• Access exam schedules and timetables
• View official notifications and circulars
• Update personal contact information
• Check internal marks
Password Issues: Use forgot password option or contact your college office for reset
Technical Support: Available through student portal helpdesk""",
            'metadata': {
                'title': 'GTU Student Portal Complete Guide',
                'url': 'https://student.gtu.ac.in',
                'category': 'general',
                'type': 'portal_guide',
                'updated': '2025-12-29'
            }
        },
        {
            'text': """GTU Programs and Courses Offered:
Undergraduate Programs: B.Tech (Engineering in 15+ branches), B.Pharm (Pharmacy), BCA (Computer Applications), B.Arch (Architecture)
Postgraduate Programs: M.Tech (20+ specializations), MBA (Management), MCA (Computer Applications), M.Pharm (Pharmacy)
Doctoral Programs: Ph.D. in Engineering, Science, Management, and Pharmacy
Popular Branches: Computer Engineering, IT, Mechanical, Civil, Electrical, Electronics & Communication
Affiliated Colleges: 250+ colleges across Gujarat
Total Students: Over 5 lakh students
Accreditation: NAAC accredited, UGC recognized state university""",
            'metadata': {
                'title': 'GTU Programs and Academic Offerings',
                'url': 'https://www.gtu.ac.in',
                'category': 'general',
                'type': 'programs',
                'updated': '2025-12-29'
            }
        },
        {
            'text': """GTU Complete Contact Information:
Full Address: Gujarat Technological University
Nr. Vishwakarma Government Engineering College
Visat-Gandhinagar Highway, Chandkheda
Ahmedabad – 382424, Gujarat, India

Phone Numbers: 079-23267521, 079-23267570
Fax: 079-23267654
Email: registrar@gtu.edu.in
Exam Section Email: exam@gtu.edu.in
Website: www.gtu.ac.in
Student Portal: student.gtu.ac.in
Results Portal: gturesults.in

Office Hours: Monday to Friday, 10:30 AM to 5:30 PM
Student Helpdesk: Available through student portal""",
            'metadata': {
                'title': 'GTU Contact Details and Office Information',
                'url': 'https://www.gtu.ac.in/Contact.aspx',
                'category': 'general',
                'type': 'contact',
                'updated': '2025-12-29'
            }
        }
    ]
    
    # Add documents to vector database
    print("📦 Adding updated documents to database...")
    print()
    
    try:
        for doc in documents:
            category = doc['metadata']['category']
            vector_db.add_documents([doc], category)
            print(f"   ✅ Added: {doc['metadata']['title']}")
        
        print()
        print("=" * 60)
        print("     DATABASE UPDATED WITH CORRECT INFORMATION!")
        print("=" * 60)
        print()
        print(f"✅ Total documents added: {len(documents)}")
        
        # Show stats
        stats = vector_db.get_stats()
        print()
        print("📊 Updated Database Statistics:")
        for collection, count in stats['collections'].items():
            print(f"   {collection}: {count} documents")
        print(f"   Total: {stats['total_documents']} documents")
        print()
        print("🎉 Correct Vice Chancellor info now in database!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        logger.error(f"Error updating database: {e}")
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    update_vc_info()
