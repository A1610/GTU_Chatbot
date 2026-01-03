"""
Initial scrape script for GTU Virtual Assistant
Runs comprehensive scraping to populate the vector database
"""
import sys
from pathlib import Path

# Add parent directory to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.scrapers.scheduler import get_scheduler
from backend.utils.logger import setup_logger

logger = setup_logger("initial_scrape")


def main():
    """Run initial comprehensive scrape"""
    print("=" * 60)
    print(" " * 15 + "GTU INITIAL SCRAPING")
    print("=" * 60)
    print()
    
    logger.info("Starting initial comprehensive scrape...")
    print("🚀 Starting comprehensive scraping of GTU website...")
    print("⏳ This may take a few minutes...")
    print()
    
    # Get scheduler and trigger manual scrape
    scheduler = get_scheduler()
    status = scheduler.trigger_manual_scrape()
    
    print()
    print("=" * 60)
    print("                 SCRAPING COMPLETE!")
    print("=" * 60)
    print()
    print(f"✅ Total documents scraped: {status['documents_scraped']}")
    print(f"📝 Total chunks created: {status.get('chunks_created', 0)}")
    print(f"📅 Timestamp: {status['timestamp']}")
    
    if status['errors']:
        print()
        print(f"⚠️  Errors encountered: {len(status['errors'])}")
        for error in status['errors']:
            print(f"   - {error}")
    else:
        print()
        print("🎉 No errors! All scrapers completed successfully!")
    
    print()
    print("=" * 60)
    print("Your chatbot is now ready to answer GTU questions!")
    print("=" * 60)
    

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Scraping interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Critical error: {e}")
        logger.error(f"Critical error in initial scrape: {e}")
        sys.exit(1)
