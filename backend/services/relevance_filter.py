"""
Relevance filter service
Detects if queries are GTU-related and provides appropriate responses for non-GTU questions
"""
from typing import Dict, Any, Optional
import re
from backend.utils.logger import setup_logger

logger = setup_logger("relevance_filter")


class RelevanceFilter:
    """Filter to detect GTU-relevant queries"""
    
    def __init__(self):
        """Initialize relevance filter with GTU-related keywords"""
        
        # GTU-related keywords
        self.gtu_keywords = [
            # University names
            r'\b(gtu|gujarat technological university|gujarat tech)\b',
            
            # Academic terms
            r'\b(result|exam|examination|semester|enrollment|student)\b',
            r'\b(admission|eligibility|course|syllabus|curriculum)\b',
            r'\b(college|university|academic|degree|diploma)\b',
            r'\b(btech|mtech|mba|mca|bca|pharm|engineering)\b',
            
            # GTU-specific portals and services
            r'\b(gturesults|student portal|circular|notification)\b',
            r'\b(acpc|counseling|seat allotment)\b',
            
            # Exams and entrance tests
            r'\b(gujcet|jee|gate|cat|mat|cmat|entrance)\b',
            
            # Common student queries
            r'\b(marks|grades|certificate|transcript|verification)\b',
            r'\b(login|password|portal access)\b',
            r'\b(contact|office|helpdesk|registrar)\b',
            
            # Programs and departments
            r'\b(department|faculty|program|specialization)\b',
            r'\b(pharmacy|management|computer|mechanical|civil)\b'
        ]
        
        # Non-GTU patterns (strong indicators)
        self.non_gtu_patterns = [
            r'\b(weather|climate|temperature|forecast)\b',
            r'\b(movie|film|entertainment|celebrity)\b',
            r'\b(recipe|cooking|food|restaurant)\b',
            r'\b(sports|cricket|football|match)\b',
            r'\b(stock|market|trading|investment)\b',
            r'\b(joke|funny|humor|story)\b',
            r'\b(general knowledge|history|geography|politics)\b'
        ]
        
        logger.info("Relevance filter initialized")
    
    def is_gtu_related(self, query: str) -> bool:
        """
        Check if query is GTU-related
        
        Args:
            query: User query
            
        Returns:
            True if GTU-related, False otherwise
        """
        query_lower = query.lower()
        
        # Check for strong non-GTU indicators first
        for pattern in self.non_gtu_patterns:
            if re.search(pattern, query_lower):
                logger.info(f"Query identified as non-GTU: {query[:50]}...")
                return False
        
        # Check for GTU-related keywords
        for keyword in self.gtu_keywords:
            if re.search(keyword, query_lower):
                logger.debug(f"Query identified as GTU-related: {query[:50]}...")
                return True
        
        # If no strong indicators either way, be lenient and assume GTU-related
        # (better to try to answer than reject)
        logger.debug(f"Query classification unclear, assuming GTU-related: {query[:50]}...")
        return True
    
    def get_non_gtu_response(self) -> Dict[str, Any]:
        """
        Get apologetic response for non-GTU queries
        
        Returns:
            Response dictionary with apologetic message
        """
        response = {
            'response': """I apologize, but I can only answer questions related to **Gujarat Technological University (GTU)**. 

I don't have information about this topic. 

**I can help you with:**
• 📚 GTU exam results and schedules
• 🎓 Admission processes and eligibility
• 📝 Circulars and notifications
• 🏛️ University information and contact details
• 💼 Programs and courses offered
• 🔑 Student portal access
• 📜 Certificates and transcripts

**Please ask me something about GTU!** For example:
→ "How to check GTU results?"
→ "What is the GTU admission process?"
→ "Where is GTU located?"
""",
            'sources': [
                {
                    'title': 'GTU Virtual Assistant Guidelines',
                    'url': 'https://www.gtu.ac.in',
                    'category': 'system',
                    'collection': 'general'
                }
            ]
        }
        
        logger.info("Generated non-GTU apologetic response")
        return response


# Global singleton instance
_relevance_filter = None


def get_relevance_filter() -> RelevanceFilter:
    """
    Get relevance filter instance
    
    Returns:
        RelevanceFilter instance
    """
    global _relevance_filter
    if _relevance_filter is None:
        _relevance_filter = RelevanceFilter()
    return _relevance_filter
