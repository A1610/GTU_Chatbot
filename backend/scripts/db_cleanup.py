"""
Database cleanup script
Removes duplicates and low-quality documents from vector database
"""
import sys
from pathlib import Path
import shutil
from datetime import datetime

# Add backend to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.services.vector_db_service import get_vector_db_service
from backend.utils.logger import setup_logger
from backend.config import settings
import hashlib

logger = setup_logger("db_cleanup")


def backup_database():
    """Create backup of vector database"""
    try:
        db_path = Path(settings.vector_db_path)
        if not db_path.exists():
            print("⚠️  Database path does not exist, skipping backup")
            return True
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = db_path.parent / f"chromadb_backup_{timestamp}"
        
        print(f"📦 Creating backup: {backup_path}")
        shutil.copytree(db_path, backup_path)
        print("✅ Backup created successfully")
        return True
        
    except Exception as e:
        logger.error(f"Error creating backup: {e}")
        print(f"❌ Backup failed: {e}")
        return False


def cleanup_database():
    """Clean up vector database"""
    
    print("=" * 60)
    print("GTU VECTOR DATABASE CLEANUP")
    print("=" * 60)
    print()
    
    # Confirm cleanup
    print("⚠️  WARNING: This will modify your vector database")
    print()
    response = input("Do you want to create a backup first? (yes/no): ").strip().lower()
    
    if response in ['yes', 'y']:
        if not backup_database():
            print("❌ Backup failed. Aborting cleanup.")
            return 1
        print()
    
    response = input("Proceed with cleanup? (yes/no): ").strip().lower()
    if response not in ['yes', 'y']:
        print("❌ Cleanup cancelled")
        return 0
    
    print()
    print("🧹 Starting cleanup...")
    print()
    
    try:
        db_service = get_vector_db_service()
        
        total_removed = 0
        
        for collection_name, collection in db_service.collections.items():
            print(f"Cleaning collection: {collection_name}")
            
            try:
                count = collection.count()
                
                if count == 0:
                    print("   ⏭️  Empty, skipping")
                    print()
                    continue
                
                # Get all documents
                results = collection.get()
                
                if not results or not results.get('documents'):
                    print("   ⏭️  No documents, skipping")
                    print()
                    continue
                
                documents = results['documents']
                ids = results['ids']
                metadatas = results.get('metadatas', [])
                
                # Track hashes and IDs to remove
                seen_hashes = {}
                ids_to_remove = []
                
                for i, (doc, doc_id) in enumerate(zip(documents, ids)):
                    # Check for duplicates
                    doc_hash = hashlib.md5(doc.encode()).hexdigest()
                    
                    if doc_hash in seen_hashes:
                        ids_to_remove.append(doc_id)
                        continue
                    
                    seen_hashes[doc_hash] = doc_id
                    
                    # Check for low quality (< 50 characters)
                    if len(doc) < 50:
                        ids_to_remove.append(doc_id)
                        continue
                    
                    # Check for missing metadata
                    if i < len(metadatas):
                        meta = metadatas[i]
                        if not meta or not meta.get('title'):
                            ids_to_remove.append(doc_id)
                            continue
                
                # Remove identified documents
                if ids_to_remove:
                    collection.delete(ids=ids_to_remove)
                    print(f"   ✅ Removed {len(ids_to_remove)} documents")
                    total_removed += len(ids_to_remove)
                else:
                    print("   ✨ Collection is clean")
                
                print()
                
            except Exception as e:
                logger.error(f"Error cleaning collection {collection_name}: {e}")
                print(f"   ❌ Error: {e}")
                print()
        
        print("=" * 60)
        print(f"✅ Cleanup complete!")
        print(f"   Total documents removed: {total_removed}")
        print("=" * 60)
        
    except Exception as e:
        logger.error(f"Error during cleanup: {e}")
        print(f"❌ Error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(cleanup_database())
