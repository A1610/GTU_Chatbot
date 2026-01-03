"""
Health check script for GTU Virtual Assistant
Verifies all system components are running correctly
"""
import sys
import requests
from pathlib import Path
from typing import Dict, Any, Tuple

# Add parent directory to path
backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(backend_dir.parent))

from backend.config import settings


class Colors:
    """ANSI color codes for terminal output"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'


def print_header(text: str):
    """Print a formatted header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{text:^60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")


def print_status(component: str, status: bool, message: str = ""):
    """Print component status with color coding"""
    status_icon = f"{Colors.GREEN}✓{Colors.END}" if status else f"{Colors.RED}✗{Colors.END}"
    status_text = f"{Colors.GREEN}OK{Colors.END}" if status else f"{Colors.RED}FAILED{Colors.END}"
    
    print(f"{status_icon} {Colors.BOLD}{component:<30}{Colors.END} [{status_text}]")
    if message:
        print(f"  └─ {message}")


def check_backend_api() -> Tuple[bool, str]:
    """Check if backend API is running"""
    try:
        url = f"http://{settings.api_host.replace('0.0.0.0', 'localhost')}:{settings.api_port}/"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            return True, f"Version: {data.get('version', 'unknown')}"
        else:
            return False, f"HTTP {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "Connection refused - Server not running"
    except requests.exceptions.Timeout:
        return False, "Request timeout"
    except Exception as e:
        return False, f"Error: {str(e)}"


def check_health_endpoint() -> Tuple[bool, str]:
    """Check health endpoint"""
    try:
        url = f"http://{settings.api_host.replace('0.0.0.0', 'localhost')}:{settings.api_port}/api/health"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            return True, f"Status: {data.get('status', 'unknown')}"
        else:
            return False, f"HTTP {response.status_code}"
    except Exception as e:
        return False, f"Error: {str(e)}"


def check_ollama_service() -> Tuple[bool, str]:
    """Check if Ollama service is running"""
    try:
        response = requests.get(f"{settings.ollama_base_url}/api/tags", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            models = data.get('models', [])
            model_names = [m.get('name', '') for m in models]
            
            # Check if configured model is available
            if settings.ollama_model in model_names:
                return True, f"Model '{settings.ollama_model}' available ({len(models)} total models)"
            else:
                return False, f"Model '{settings.ollama_model}' not found. Available: {', '.join(model_names)}"
        else:
            return False, f"HTTP {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "Connection refused - Ollama not running"
    except Exception as e:
        return False, f"Error: {str(e)}"


def check_vector_db() -> Tuple[bool, str]:
    """Check vector database"""
    try:
        db_path = Path(settings.vector_db_path)
        if db_path.exists():
            # Try to get stats from the API
            try:
                url = f"http://{settings.api_host.replace('0.0.0.0', 'localhost')}:{settings.api_port}/api/admin/db/stats"
                response = requests.get(url, timeout=5)
                
                if response.status_code == 200:
                    data = response.json()
                    total_docs = data.get('total_documents', 0)
                    return True, f"Database initialized with {total_docs} documents"
                else:
                    return True, f"Database exists at {db_path}"
            except:
                return True, f"Database exists at {db_path}"
        else:
            return False, f"Database directory not found at {db_path}"
    except Exception as e:
        return False, f"Error: {str(e)}"


def check_environment() -> Tuple[bool, str]:
    """Check environment configuration"""
    try:
        env_file = backend_dir / ".env"
        if env_file.exists():
            return True, f"Environment file found"
        else:
            return True, f"Using default configuration (no .env file)"
    except Exception as e:
        return False, f"Error: {str(e)}"


def get_summary(results: Dict[str, Tuple[bool, str]]) -> str:
    """Generate summary of health check"""
    total = len(results)
    passed = sum(1 for status, _ in results.values() if status)
    failed = total - passed
    
    if failed == 0:
        return f"{Colors.GREEN}{Colors.BOLD}All systems operational!{Colors.END}"
    elif passed > failed:
        return f"{Colors.YELLOW}{Colors.BOLD}System partially operational ({passed}/{total} checks passed){Colors.END}"
    else:
        return f"{Colors.RED}{Colors.BOLD}System has critical issues ({failed}/{total} checks failed){Colors.END}"


def main():
    """Run all health checks"""
    print_header("GTU Virtual Assistant - Health Check")
    
    # Run all checks
    checks = {
        "Environment Configuration": check_environment(),
        "Backend API Server": check_backend_api(),
        "Health Endpoint": check_health_endpoint(),
        "Ollama LLM Service": check_ollama_service(),
        "Vector Database": check_vector_db(),
    }
    
    # Display results
    for component, (status, message) in checks.items():
        print_status(component, status, message)
    
    # Print summary
    print(f"\n{Colors.BOLD}Summary:{Colors.END}")
    print(get_summary(checks))
    
    # Print recommendations
    any_failed = any(not status for status, _ in checks.values())
    if any_failed:
        print(f"\n{Colors.BOLD}{Colors.YELLOW}Recommendations:{Colors.END}")
        
        if not checks["Backend API Server"][0]:
            print(f"  • Start the backend server: {Colors.BOLD}python main.py{Colors.END} or run {Colors.BOLD}start_backend.bat{Colors.END}")
        
        if not checks["Ollama LLM Service"][0]:
            print(f"  • Install and start Ollama: {Colors.BOLD}https://ollama.ai{Colors.END}")
            print(f"  • Pull the required model: {Colors.BOLD}ollama pull {settings.ollama_model}{Colors.END}")
        
        if not checks["Vector Database"][0]:
            print(f"  • Run initial scrape to populate database: {Colors.BOLD}python backend/scripts/initial_scrape.py{Colors.END}")
    
    print()
    
    # Exit with appropriate code
    sys.exit(0 if not any_failed else 1)


if __name__ == "__main__":
    main()
