"""Check what's actually in the database"""
import sys
from pathlib import Path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.vector_db_service import get_vector_db_service

db = get_vector_db_service()

print("=" * 60)
print("CHECKING DATABASE CONTENTS")
print("=" * 60)

for coll_name, collection in db.collections.items():
    count = collection.count()
    print(f"\n📁 {coll_name}: {count} documents")
    
    if count > 0:
        # Get first few documents
        results = collection.get(limit=min(count, 3))
        if results and results.get('documents'):
            for i, doc in enumerate(results['documents'], 1):
                print(f"\n  Doc {i}:")
                print(f"    Text (first 100 chars): {doc[:100]}...")
                if results.get('metadatas'):
                    print(f"    Metadata: {results['metadatas'][i-1]}")
