"""Test script to check database and search"""
import sys
from pathlib import Path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.vector_db_service import get_vector_db_service

print("=" * 60)
print("DATABASE DEBUG CHECK")
print("=" * 60)
print()

# Check database stats
db = get_vector_db_service()
stats = db.get_stats()

print("📊 DATABASE STATS:")
print(f"   Total documents: {stats['total_documents']}")
for collection, count in stats['collections'].items():
    print(f"   {collection}: {count}")
print()

# Test search
print("🔍 TESTING SEARCH:")
queries = ["Vice Chancellor", "results", "admission"]

for query in queries:
    results = db.search(query, n_results=3)
    print(f"\nQuery: '{query}'")
    print(f"Results found: {len(results)}")
    for i, result in enumerate(results, 1):
        print(f"  {i}. {result['metadata'].get('title', 'No title')}")
        print(f"     Distance: {result.get('distance', 'N/A')}")
        print(f"     Collection: {result.get('collection', 'N/A')}")
