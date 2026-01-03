"""
Query classification service
Classifies user queries to route to appropriate vector database collections
"""
from typing import Optional
import re
from backend.utils.logger import setup_logger

logger = setup_logger("query_classifier")


class QueryClassifier:
    """Classify queries to optimize vector search"""
    
    def __init__(self):
        """Initialize query classifier with keyword patterns"""
        
        # Keywords for each category
        self.patterns = {
            'notifications': [
                r'\b(notification|circular|notice|announcement|news|latest|update|alert)\b',
                r'\b(what\'s new|recent|published|declared)\b'
            ],
            'results': [
                r'\b(result|marks|grades|score|performance|pass|fail)\b',
                r'\b(gturesults|check result|view result|result status)\b',
                r'\b(semester result|exam result)\b'
            ],
            'admissions': [
                r'\b(admission|apply|eligibility|entrance|seat|counseling|acpc)\b',
                r'\b(how to join|enroll|registration|admission process)\b',
                r'\b(btech|mtech|mba|mca|pharm|b\.tech|m\.tech admission)\b',
                r'\b(gujcet|jee|gate|cat|mat|cmat)\b'
            ],
            'general': [
                r'\b(contact|phone|email|address|location|office)\b',
                r'\b(about gtu|what is gtu|university|campus|facilities)\b',
                r'\b(syllabus|curriculum|course|program|department|college)\b',
                r'\b(portal|login|password|student portal|website)\b',
                r'\b(exam|examination|schedule|timetable|date sheet)\b',
                r'\b(certificate|transcript|document|verification)\b'
            ]
        }
        
        logger.info("Query classifier initialized")
    
    def classify(self, query: str) -> Optional[str]:
        """
        Classify query into a category
        
        Args:
            query: User query
            
        Returns:
            Category name or None for general search
        """
        query_lower = query.lower()
        
        # Check each category
        category_scores = {}
        
        for category, patterns in self.patterns.items():
            score = 0
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    score += 1
            
            if score > 0:
                category_scores[category] = score
        
        # Return category with highest score
        if category_scores:
            best_category = max(category_scores, key=category_scores.get)
            logger.debug(f"Classified query '{query[:50]}...' as '{best_category}'")
            return best_category
        
        logger.debug(f"No specific category for query: {query[:50]}...")
        return None  # Search all collections


# Global singleton instance
_query_classifier = None


def get_query_classifier() -> QueryClassifier:
    """
    Get query classifier instance
    
    Returns:
        QueryClassifier instance
    """
    global _query_classifier
    if _query_classifier is None:
        _query_classifier = QueryClassifier()
    return _query_classifier
