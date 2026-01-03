"""
Comprehensive GTU Website Scraper
Runs ALL scrapers to get complete real-time data from GTU website
"""
import sys
from pathlib import Path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.scrapers.gtu_info_scraper import GTUInfoScraper
from backend.scrapers.notification_scraper import NotificationScraper
from backend.scrapers.result_scraper import ResultScraper
from backend.scrapers.admission_scraper import AdmissionScraper
from backend.scrapers.examination_scraper import ExaminationScraper
from backend.scrapers.syllabus_scraper import SyllabusScraper
from backend.scrapers.faq_scraper import FAQScraper
from backend.services.vector_db_service import get_vector_db_service
from backend.services.chunking_service import ChunkingService
from backend.utils.logger import setup_logger

logger = setup_logger("comprehensive_scraper")

def run_comprehensive_scrape():
    """Run all scrapers and populate database"""
    
    print("=" * 70)
    print(" " * 15 + "🚀 COMPREHENSIVE GTU WEBSITE SCRAPING")
    print("=" * 70)
    print()
    print("This will scrape ALL GTU pages for real-time information...")
    print()
    
    # Initialize services
    vector_db = get_vector_db_service()
    chunking_service = ChunkingService()
    
    # Define all scrapers with categories
    scrapers = [
        ("GTU Information (About, Contact, Governance, etc.)", GTUInfoScraper, "general"),
        ("Notifications & Circulars", NotificationScraper, "notifications"),
        ("Results Information", ResultScraper, "results"),
        ("Admissions Process", AdmissionScraper, "admissions"),
        ("Examination Details", ExaminationScraper, "general"),
        ("Syllabus Information", SyllabusScraper, "general"),
        ("FAQs", FAQScraper, "general"),
    ]
    
    total_docs = 0
    total_chunks = 0
    errors = []
    
    # Run each scraper
    for i, (scraper_name, ScraperClass, category) in enumerate(scrapers, 1):
        print(f"\n[{i}/{len(scrapers)}] 📥 Scraping {scraper_name}...")
        print("-" * 70)
        
        try:
            scraper = ScraperClass()
            documents = scraper.scrape()
            
            if documents:
                print(f"   ✅ Scraped {len(documents)} documents")
                
                # Chunk documents
                chunks = chunking_service.chunk_documents(documents)
                print(f"   📦 Created {len(chunks)} chunks")
                
                # Add to database
                vector_db.add_documents(chunks, category)
                print(f"   💾 Stored in '{category}' collection")
                
                total_docs += len(documents)
                total_chunks += len(chunks)
            else:
                print(f"   ⚠️  No documents found")
                
        except Exception as e:
            error_msg = f"{scraper_name}: {str(e)}"
            logger.error(error_msg)
            errors.append(error_msg)
            print(f"   ❌ Error: {str(e)[:100]}")
    
    # Final summary
    print()
    print("=" * 70)
    print(" " * 20 + "📊 SCRAPING COMPLETE!")
    print("=" * 70)
    print()
    print(f"✅ Total Documents Scraped: {total_docs}")
    print(f"📦 Total Chunks Created: {total_chunks}")
    
    # Show database stats
    stats = vector_db.get_stats()
    print()
    print("💾 Database Statistics:")
    for collection, count in stats['collections'].items():
        print(f"   {collection}: {count} documents")
    print(f"   TOTAL: {stats['total_documents']} documents")
    
    if errors:
        print()
        print(f"⚠️  Errors Encountered: {len(errors)}")
        for error in errors:
            print(f"   - {error[:100]}...")
    else:
        print()
        print("🎉 No errors! All scrapers completed successfully!")
    
    print()
    print("=" * 70)
    print("Your chatbot now has comprehensive, real-time GTU data!")
    print("=" * 70)
    print()
    
    return total_docs, total_chunks, errors

if __name__ == "__main__":
    try:
        run_comprehensive_scrape()
    except KeyboardInterrupt:
        print("\n\n❌ Scraping interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Critical error: {e}")
        logger.error(f"Critical error: {e}")
        sys.exit(1)
