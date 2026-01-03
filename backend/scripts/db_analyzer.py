"""
Database analyzer script
Analyzes vector database for statistics, duplicates, and quality issues
"""
import sys
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger
import hashlib
from collections import defaultdict

logger = setup_logger("db_analyzer")


def analyze_database():
    """Analyze vector database for statistics and issues"""
    
    print("=" * 60)
    print("GTU VECTOR DATABASE ANALYZER")
    print("=" * 60)
    print()
    
    try:
        # Get vector DB service
        db_service = get_vector_db_service()
        
        # Get overall statistics
        stats = db_service.get_stats()
        
        print("📊 Overall Statistics:")
        print(f"   Total Documents: {stats['total_documents']}")
        print()
        
        print("📁 Collections:")
        for collection_name, count in stats['collections'].items():
            print(f"   - {collection_name}: {count} documents")
        print()
        
        # Analyze each collection
        print("🔍 Detailed Analysis:")
        print()
        
        all_duplicates = 0
        all_low_quality = 0
        text_hashes = defaultdict(list)
        
        for collection_name, collection in db_service.collections.items():
            print(f"Collection: {collection_name}")
            print("-" * 40)
            
            try:
                # Get all documents from collection
                count = collection.count()
                
                if count == 0:
                    print("   ⚠️  Empty collection")
                    print()
                    continue
                
                # Get sample of documents
                sample_size = min(count, 100)
                results = collection.get(limit=sample_size)
                
                if not results or not results.get('documents'):
                    print("   ⚠️  No documents found")
                    print()
                    continue
                
                documents = results['documents']
                metadatas = results.get('metadatas', [])
                
                # Check for duplicates
                local_hashes = {}
                duplicates = 0
                
                for i, doc in enumerate(documents):
                    doc_hash = hashlib.md5(doc.encode()).hexdigest()
                    
                    if doc_hash in local_hashes:
                        duplicates += 1
                    else:
                        local_hashes[doc_hash] = i
                    
                    # Track across collections
                    text_hashes[doc_hash].append(collection_name)
                
                # Check for low quality documents
                low_quality = sum(1 for doc in documents if len(doc) < 50)
                
                # Check for missing metadata
                missing_metadata = sum(1 for meta in metadatas if not meta or not meta.get('title'))
                
                print(f"   Total: {count} documents")
                print(f"   Sampled: {len(documents)} documents")
                
                if duplicates > 0:
                    print(f"   ⚠️  Duplicates found: {duplicates}")
                    all_duplicates += duplicates
                
                if low_quality > 0:
                    print(f"   ⚠️  Low quality (<50 chars): {low_quality}")
                    all_low_quality += low_quality
                
                if missing_metadata > 0:
                    print(f"   ⚠️  Missing metadata: {missing_metadata}")
                
                # Document length statistics
                avg_length = sum(len(doc) for doc in documents) / len(documents)
                print(f"   ℹ️  Average doc length: {avg_length:.0f} characters")
                
                print()
                
            except Exception as e:
                logger.error(f"Error analyzing collection {collection_name}: {e}")
                print(f"   ❌ Error analyzing: {e}")
                print()
        
        # Cross-collection duplicate check
        cross_duplicates = sum(1 for collections in text_hashes.values() if len(collections) > 1)
        
        print("=" * 60)
        print("📋 Summary:")
        print(f"   Total duplicates in collections: {all_duplicates}")
        print(f"   Cross-collection duplicates: {cross_duplicates}")
        print(f"   Low quality documents: {all_low_quality}")
        print()
        
        if all_duplicates > 0 or all_low_quality > 0:
            print("💡 Recommendation:")
            print("   Run db_cleanup.py to remove duplicates and low-quality documents")
        else:
            print("✅ Database looks healthy!")
        
        print("=" * 60)
        
    except Exception as e:
        logger.error(f"Error analyzing database: {e}")
        print(f"❌ Error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(analyze_database())
