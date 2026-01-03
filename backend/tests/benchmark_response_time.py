"""
Response time benchmarking script
Tests and compares response times before and after optimization
"""
import sys
import asyncio
import time
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.rag_service import get_rag_service
from backend.utils.logger import setup_logger

logger = setup_logger("benchmark")

# Test queries
TEST_QUERIES = [
    "How to check GTU results?",
    "What is the GTU admission process for B.Tech?",
    "Tell me GTU contact information",
    "Where is GTU located?",
    "What courses does GTU offer?",
    "How to apply for GTU admission?",
    "GTU exam schedule",
    "What is the eligibility for MBA at GTU?",
    "How to login to student portal?",
    "GTU phone number"
]


async def benchmark_query(rag_service, query: str, iteration: int = 1):
    """Benchmark a single query"""
    try:
        start_time = time.time()
        
        result = await rag_service.query(query=query)
        
        end_time = time.time()
        elapsed = end_time - start_time
        
        return {
            'query': query,
            'iteration': iteration,
            'time': elapsed,
            'success': True,
            'response_length': len(result.get('response', '')),
            'sources_count': len(result.get('sources', []))
        }
        
    except Exception as e:
        logger.error(f"Error benchmarking query: {e}")
        return {
            'query': query,
            'iteration': iteration,
            'time': 0,
            'success': False,
            'error': str(e)
        }


async def run_benchmark():
    """Run complete benchmark suite"""
    
    print("=" * 70)
    print("GTU CHATBOT RESPONSE TIME BENCHMARK")
    print("=" * 70)
    print()
    
    try:
        rag_service = get_rag_service()
        
        print(f"Testing {len(TEST_QUERIES)} queries...")
        print()
        
        results = []
        
        # First run (cold cache)
        print("🔵 FIRST RUN (Cold Cache)")
        print("-" * 70)
        
        for i, query in enumerate(TEST_QUERIES, 1):
            print(f"{i}. Testing: {query[:50]}...")
            
            result = await benchmark_query(rag_service, query, iteration=1)
            results.append(result)
            
            if result['success']:
                print(f"   ⏱️  Time: {result['time']:.2f}s | Response: {result['response_length']} chars | Sources: {result['sources_count']}")
            else:
                print(f"   ❌ Error: {result.get('error', 'Unknown')}")
            
            # Small delay between queries
            await asyncio.sleep(0.5)
        
        print()
        
        # Second run (warm cache - same queries)
        print("🟢 SECOND RUN (Warm Cache - Testing Cache Performance)")
        print("-" * 70)
        
        cache_results = []
        
        for i, query in enumerate(TEST_QUERIES, 1):
            print(f"{i}. Testing: {query[:50]}...")
            
            result = await benchmark_query(rag_service, query, iteration=2)
            cache_results.append(result)
            
            if result['success']:
                print(f"   ⏱️  Time: {result['time']:.2f}s")
                
                # Check if significantly faster (likely cached)
                first_run_time = results[i-1]['time']
                if result['time'] < first_run_time * 0.1:  # 10x faster
                    print(f"   ✅ CACHED! ({first_run_time:.2f}s → {result['time']:.2f}s)")
            else:
                print(f"   ❌ Error: {result.get('error', 'Unknown')}")
            
            await asyncio.sleep(0.3)
        
        print()
        
        # Calculate statistics
        print("=" * 70)
        print("📊 BENCHMARK RESULTS")
        print("=" * 70)
        print()
        
        successful_results = [r for r in results if r['success']]
        successful_cache = [r for r in cache_results if r['success']]
        
        if successful_results:
            avg_time = sum(r['time'] for r in successful_results) / len(successful_results)
            min_time = min(r['time'] for r in successful_results)
            max_time = max(r['time'] for r in successful_results)
            
            print("First Run (Cold Cache):")
            print(f"   Average Response Time: {avg_time:.2f} seconds")
            print(f"   Minimum Response Time: {min_time:.2f} seconds")
            print(f"   Maximum Response Time: {max_time:.2f} seconds")
            print(f"   Success Rate: {len(successful_results)}/{len(results)} ({len(successful_results)/len(results)*100:.1f}%)")
            print()
        
        if successful_cache:
            avg_cache_time = sum(r['time'] for r in successful_cache) / len(successful_cache)
            min_cache_time = min(r['time'] for r in successful_cache)
            max_cache_time = max(r['time'] for r in successful_cache)
            
            print("Second Run (Warm Cache):")
            print(f"   Average Response Time: {avg_cache_time:.2f} seconds")
            print(f"   Minimum Response Time: {min_cache_time:.2f} seconds")
            print(f"   Maximum Response Time: {max_cache_time:.2f} seconds")
            print()
            
            if successful_results:
                improvement = ((avg_time - avg_cache_time) / avg_time) * 100
                speedup = avg_time / avg_cache_time if avg_cache_time > 0 else 0
                
                print(f"🚀 Cache Performance:")
                print(f"   Speed Improvement: {improvement:.1f}%")
                print(f"   Speedup Factor: {speedup:.1f}x faster")
                print()
        
        # Performance assessment
        print("=" * 70)
        
        if successful_results:
            if avg_time <= 5:
                print("✅ EXCELLENT! Average response time is under 5 seconds.")
            elif avg_time <= 10:
                print("⚠️  GOOD. Average response time is acceptable but could be improved.")
            else:
                print("❌ NEEDS IMPROVEMENT. Average response time exceeds 10 seconds.")
        
        print("=" * 70)
        
    except Exception as e:
        logger.error(f"Benchmark failed: {e}")
        print(f"❌ Error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(run_benchmark()))
