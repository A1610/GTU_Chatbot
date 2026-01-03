"""
Test relevance filter functionality
"""
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.relevance_filter import get_relevance_filter


def test_relevance_filter():
    """Test GTU relevance detection"""
    
    print("=" * 60)
    print("RELEVANCE FILTER TESTS")
    print("=" * 60)
    print()
    
    filter_service = get_relevance_filter()
    
    # Test GTU-related queries
    gtu_queries = [
        "How to check GTU results?",
        "What is the admission process?",
        "GTU contact information",
        "Tell me about engineering courses",
        "How to login to student portal?",
        "What is the exam schedule?",
        "Eligibility for MBA",
        "Where is the university located?"
    ]
    
    # Test non-GTU queries
    non_gtu_queries = [
        "What's the weather today?",
        "Tell me a joke",
        "Who won the cricket match?",
        "What are the stock market trends?",
        "Recipe for pizza",
        "Latest movies in cinema",
        "Who is the president of USA?"
    ]
    
    print("🎓 Testing GTU-Related Queries:")
    print("-" * 60)
    
    gtu_correct = 0
    for query in gtu_queries:
        is_gtu = filter_service.is_gtu_related(query)
        status = "✅" if is_gtu else "❌ FAIL"
        print(f"{status} '{query[:45]}...' → {is_gtu}")
        if is_gtu:
            gtu_correct += 1
    
    print()
    print(f"GTU Detection Accuracy: {gtu_correct}/{len(gtu_queries)} ({gtu_correct/len(gtu_queries)*100:.1f}%)")
    print()
    
    print("🚫 Testing Non-GTU Queries:")
    print("-" * 60)
    
    non_gtu_correct = 0
    for query in non_gtu_queries:
        is_gtu = filter_service.is_gtu_related(query)
        status = "✅" if not is_gtu else "❌ FAIL"
        print(f"{status} '{query[:45]}...' → {is_gtu}")
        if not is_gtu:
            non_gtu_correct += 1
    
    print()
    print(f"Non-GTU Detection Accuracy: {non_gtu_correct}/{len(non_gtu_queries)} ({non_gtu_correct/len(non_gtu_queries)*100:.1f}%)")
    print()
    
    # Test apologetic response
    print("📝 Testing Apologetic Response:")
    print("-" * 60)
    
    response = filter_service.get_non_gtu_response()
    print("Response:")
    print(response['response'][:200] + "...")
    print()
    print(f"Sources: {len(response['sources'])}")
    print()
    
    # Overall results
    print("=" * 60)
    
    total_correct = gtu_correct + non_gtu_correct
    total_queries = len(gtu_queries) + len(non_gtu_queries)
    accuracy = (total_correct / total_queries) * 100
    
    print(f"Overall Accuracy: {total_correct}/{total_queries} ({accuracy:.1f}%)")
    
    if accuracy >= 90:
        print("✅ EXCELLENT! Relevance filter is working well.")
    elif accuracy >= 70:
        print("⚠️  GOOD. Some edge cases may need improvement.")
    else:
        print("❌ NEEDS IMPROVEMENT. Filter needs refinement.")
    
    print("=" * 60)
    
    return 0 if accuracy >= 80 else 1


if __name__ == "__main__":
    sys.exit(test_relevance_filter())
