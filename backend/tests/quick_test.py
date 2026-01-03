"""
Quick start script for testing optimizations
"""
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

import asyncio
from backend.services.rag_service import get_rag_service


async def quick_test():
    """Quick test of optimized system"""
    
    print("=" * 60)
    print("GTU CHATBOT QUICK TEST")
    print("=" * 60)
    print()
    
    rag_service = get_rag_service()
    
    # Test GTU query
    print("Test 1: GTU Query")
    print("-" * 60)
    query = "How to check GTU results?"
    print(f"Query: {query}")
    print()
    
    import time
    start = time.time()
    result = await rag_service.query(query)
    elapsed = time.time() - start
    
    print(f"Response ({elapsed:.2f}s):")
    print(result['response'][:300] + "...")
    print()
    print(f"Sources: {len(result['sources'])}")
    print()
    
    # Test cache (same query)
    print("Test 2: Cache Test (Same Query)")
    print("-" * 60)
    print(f"Query: {query}")
    print()
    
    start = time.time()
    result = await rag_service.query(query)
    elapsed = time.time() - start
    
    print(f"Response ({elapsed:.2f}s):")
    print(result['response'][:200] + "...")
    print()
    
    if elapsed < 0.5:
        print("✅ CACHED! Response was instant.")
    else:
        print("⚠️  Not cached or slow cache.")
    print()
    
    # Test non-GTU query
    print("Test 3: Non-GTU Query")
    print("-" * 60)
    query = "What's the weather today?"
    print(f"Query: {query}")
    print()
    
    start = time.time()
    result = await rag_service.query(query)
    elapsed = time.time() - start
    
    print(f"Response ({elapsed:.2f}s):")
    print(result['response'][:300] + "...")
    print()
    
    if "apologize" in result['response'].lower() or "gtu" in result['response'].lower():
        print("✅ Correctly identified as non-GTU!")
    else:
        print("⚠️  May not have detected non-GTU query")
    
    print()
    print("=" * 60)
    print("✅ Quick test complete!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(quick_test())
