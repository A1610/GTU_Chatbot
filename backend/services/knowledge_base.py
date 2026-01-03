"""
Static knowledge base for GTU information (fallback)
"""
from typing import Dict, Any

# Core GTU information that doesn't change frequently
GTU_KNOWLEDGE_BASE = {
    "university_info": {
        "name": "Gujarat Technological University (GTU)",
        "established": "2007",
        "location": "Ahmedabad, Gujarat, India",
        "website": "https://www.gtu.ac.in",
        "type": "State Technical University",
        "accreditation": "UGC recognized, NAAC accredited"
    },
    
    "portals": {
        "main_website": "https://www.gtu.ac.in",
        "student_portal": "https://student.gtu.ac.in",
        "results_portal": "https://www.gturesults.in",
        "circular_page": "https://www.gtu.ac.in/Circular.aspx"
    },
    
    "programs": {
        "undergraduate": [
            "B.Tech (Engineering) - Various branches",
            "B.Arch (Architecture)",
            "B.Pharm (Pharmacy)",
            "BCA (Computer Applications)"
        ],
        "postgraduate": [
            "M.Tech (Engineering) - Various specializations",
            "MBA (Business Administration)",
            "MCA (Computer Applications)",
            "M.Pharm (Pharmacy)"
        ],
        "doctoral": [
            "Ph.D. in Engineering, Science, Management, and Pharmacy"
        ]
    },
    
    "admission_info": {
        "entrance_exams": {
            "B.Tech": "GUJCET / JEE Main",
            "M.Tech": "GATE",
            "MBA": "CAT / MAT / CMAT / ATMA",
            "MCA": "Entrance Test / ACPC"
        },
        "general_process": [
            "Check eligibility criteria for desired program",
            "Appear for relevant entrance examination",
            "Register for ACPC (Admission Committee for Professional Courses) counseling",
            "Fill choices and preferences",
            "Attend counseling rounds",
            "Document verification and seat allotment",
            "Pay fees and confirm admission"
        ]
    },
    
    "student_services": {
        "result_checking": [
            "Visit https://www.gturesults.in",
            "Select your program and semester",
            "Enter enrollment number",
            "View/Download result"
        ],
        "portal_login": [
            "Visit https://student.gtu.ac.in",
            "Enter enrollment number and password",
            "Access academic information, forms, and services"
        ],
        "common_issues": {
            "forgot_password": "Use 'Forgot Password' option on student portal or contact your college office",
            "result_not_found": "Check enrollment number, wait for official declaration, or contact GTU exam section",
            "certificate_queries": "Visit student portal > Academic section > Request transcripts/certificates"
        }
    },
    
    "contact_info": {
        "address": "Gujarat Technological University, Nr. Vishwakarma Government Engineering College, Nr. Visat Three Roads, Visat - Gandhinagar Highway, Chandkheda, Ahmedabad – 382424 (Gujarat)",
        "phone": "079-23267521/570",
        "email": "registrar@gtu.edu.in",
        "helpdesk": "Available through student portal for registered students"
    },
    
    "important_links": {
        "syllabus": "https://www.gtu.ac.in/syllabus.aspx",
        "exam_schedules": "https://www.gtu.ac.in/exam.aspx",
        "affiliated_colleges": "https://www.gtu.ac.in/affiliatedcolleges.aspx",
        "departments": "https://www.gtu.ac.in/departments.aspx"
    },
    
    "faq": [
        {
            "question": "How do I check my GTU exam results?",
            "answer": "Visit https://www.gturesults.in, select your program and semester, enter your enrollment number, and view your results."
        },
        {
            "question": "What are the eligibility criteria for GTU MBA?",
            "answer": "Candidates must have a bachelor's degree (any stream) with minimum 50% marks and a valid score in CAT/MAT/CMAT/ATMA entrance exams."
        },
        {
            "question": "How can I get my GTU transcript?",
            "answer": "Log into the student portal (student.gtu.ac.in), navigate to Academic section, and request official transcripts. You can also contact the exam section directly."
        },
        {
            "question": "Where can I find GTU syllabus?",
            "answer": "Visit https://www.gtu.ac.in/syllabus.aspx and select your program, branch, and semester to download the syllabus PDF."
        },
        {
            "question": "What entrance exam is required for B.Tech admission?",
            "answer": "For B.Tech admission, you need to appear for GUJCET (Gujarat Common Entrance Test) or JEE Main."
        }
    ]
}


def get_static_knowledge() -> Dict[str, Any]:
    """
    Get static GTU knowledge base
    
    Returns:
        Knowledge base dictionary
    """
    return GTU_KNOWLEDGE_BASE


def search_static_knowledge(query: str) -> str:
    """
    Search static knowledge base for relevant information
    
    Args:
        query: Search query
        
    Returns:
        Relevant information from knowledge base
    """
    query_lower = query.lower()
    responses = []
    
    # Check for result-related queries
    if any(word in query_lower for word in ['result', 'check result', 'exam result']):
        responses.append(
            "To check GTU results:\n" +
            "\n".join(f"{i+1}. {step}" for i, step in enumerate(GTU_KNOWLEDGE_BASE['student_services']['result_checking']))
        )
    
    # Check for admission queries
    if any(word in query_lower for word in ['admission', 'eligibility', 'entrance']):
        responses.append(
            "GTU Admission Process:\n" +
            "\n".join(f"{i+1}. {step}" for i, step in enumerate(GTU_KNOWLEDGE_BASE['admission_info']['general_process']))
        )
        responses.append(f"\nEntrance Exams: {GTU_KNOWLEDGE_BASE['admission_info']['entrance_exams']}")
    
    # Check for portal/login queries
    if any(word in query_lower for word in ['portal', 'login', 'student portal']):
        responses.append(
            "Student Portal Login:\n" +
            "\n".join(f"{i+1}. {step}" for i, step in enumerate(GTU_KNOWLEDGE_BASE['student_services']['portal_login']))
        )
    
    # Check for contact queries
    if any(word in query_lower for word in ['contact', 'phone', 'email', 'address']):
        contact = GTU_KNOWLEDGE_BASE['contact_info']
        responses.append(
            f"GTU Contact Information:\n" +
            f"Address: {contact['address']}\n" +
            f"Phone: {contact['phone']}\n" +
            f"Email: {contact['email']}"
        )
    
    # Check FAQs
    for faq in GTU_KNOWLEDGE_BASE['faq']:
        if any(word in query_lower for word in faq['question'].lower().split()):
            responses.append(f"Q: {faq['question']}\nA: {faq['answer']}")
    
    return "\n\n".join(responses) if responses else ""
