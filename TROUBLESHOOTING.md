# GTU Virtual Assistant - Troubleshooting Guide

This guide helps you diagnose and fix common issues with the GTU Virtual Assistant chatbot system.

## Quick Diagnostics

### Health Check Script

The fastest way to check system status is to run the health check script:

```bash
cd c:\Users\Lenovo\Desktop\GTU-POC2
call venv\Scripts\activate
python backend\scripts\health_check.py
```

This will show you the status of all components with color-coded indicators.

---

## Common Issues and Solutions

### 1. "Uvicorn appears to be frozen/not responding"

**Symptoms:**
- Terminal shows partial output and appears to hang
- Server doesn't seem to be starting

**Cause:**
Windows PowerShell truncates long terminal output, making it appear as if the server is frozen.

**Solution:**
- **The server is likely working!** Just wait 10-30 seconds for full initialization.
- To verify it's running, open a new terminal and run:
  ```bash
  curl http://localhost:8000/api/health
  ```
  Or visit http://localhost:8000/docs in your browser.

**Prevention:**
Use the enhanced `start_backend.bat` script which provides clear status messages.

---

### 2. "Connection refused" or "Port already in use"

**Symptoms:**
- Error message: "Address already in use"
- Cannot connect to localhost:8000

**Solution:**

**Check if port 8000 is in use:**
```powershell
netstat -ano | findstr :8000
```

**Kill the process using the port:**
```powershell
# Note the PID from the netstat command, then:
taskkill /PID <PID> /F
```

**Change the port (if needed):**
Edit `backend/.env` and add:
```
API_PORT=8001
```

---

### 3. "Ollama service not available"

**Symptoms:**
- Health check shows Ollama as failed
- Chat responses fail with Ollama connection errors

**Solution:**

**1. Install Ollama (if not installed):**
- Download from: https://ollama.ai
- Install and restart your computer

**2. Verify Ollama is running:**
```bash
ollama --version
```

**3. Check Ollama service:**
```bash
# Test Ollama API
curl http://localhost:11434/api/tags
```

**4. Pull the required model:**
```bash
ollama pull phi3:mini
```

**5. List available models:**
```bash
ollama list
```

---

### 4. "Module not found" or Import errors

**Symptoms:**
- Python import errors
- "No module named..." errors

**Solution:**

**1. Ensure virtual environment is activated:**
```bash
call venv\Scripts\activate
```

**2. Reinstall dependencies:**
```bash
cd c:\Users\Lenovo\Desktop\GTU-POC2
pip install -r backend\requirements.txt
```

**3. Check Python version (requires 3.8+):**
```bash
python --version
```

---

### 5. "Vector database empty" or "No search results"

**Symptoms:**
- Chatbot responds but says it has no information
- Database stats show 0 documents

**Solution:**

**Run initial scrape to populate database:**
```bash
cd c:\Users\Lenovo\Desktop\GTU-POC2
call venv\Scripts\activate
python backend\scripts\initial_scrape.py
```

This will scrape GTU website and populate the vector database.

**Check database stats:**
Visit http://localhost:8000/api/admin/db/stats in your browser.

---

### 6. "Frontend can't connect to backend"

**Symptoms:**
- Frontend shows "disconnected" or "server error"
- CORS errors in browser console

**Solution:**

**1. Verify backend is running:**
```bash
curl http://localhost:8000/api/health
```

**2. Check CORS configuration:**
Edit `backend/.env` and ensure:
```
CORS_ORIGINS=http://localhost:8501,http://localhost:3000,http://localhost:5173
```
(Add your frontend URL if different)

**3. Check frontend API configuration:**
Verify `frontend/src/services/api.js` has the correct backend URL:
```javascript
const API_BASE_URL = 'http://localhost:8000';
```

---

### 7. "ChromaDB initialization errors"

**Symptoms:**
- Errors about SQLite or ChromaDB on startup
- Database connection failures

**Solution:**

**1. Delete and recreate the database:**
```bash
cd c:\Users\Lenovo\Desktop\GTU-POC2\backend
rmdir /s /q data\chromadb
python scripts\initial_scrape.py
```

**2. Check disk space:**
Ensure you have at least 1GB of free space.

---

## Verification Commands

### Check if backend is accessible

```bash
# Using Python
python -c "import requests; print(requests.get('http://localhost:8000/').json())"

# Using PowerShell (with -UseBasicParsing to avoid prompts)
curl http://localhost:8000/ -UseBasicParsing
```

### Check Ollama models

```bash
ollama list
```

### Check ChromaDB stats

```bash
curl http://localhost:8000/api/admin/db/stats
```

### View backend logs

```bash
type backend\logs\app.log
```

---

## Understanding Terminal Output

When starting the backend with `python main.py` or `start_backend.bat`, you should see:

1. **Initial messages:**
   ```
   INFO:     Will watch for changes in these directories...
   INFO:     Started reloader process...
   ```

2. **Embedding model loading (~5-10 seconds):**
   ```
   INFO - Loading embedding model: all-MiniLM-L6-v2
   ```

3. **ChromaDB initialization (~2-5 seconds):**
   ```
   INFO - Initializing ChromaDB at: ./data/chromadb
   INFO - ChromaDB initialized successfully
   ```

4. **Scheduler startup:**
   ```
   INFO - Scraping scheduler started
   ```

5. **Server ready:**
   ```
   INFO:     Application startup complete.
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

**Note:** On Windows, the terminal may truncate or wrap text strangely. This is normal! As long as you see "Application startup complete", the server is running.

---

## Getting Help

If you're still experiencing issues:

1. **Run the health check script** to get a comprehensive status report
2. **Check the logs** at `backend/logs/app.log`
3. **Review the documentation:**
   - [SETUP_GUIDE.md](./SETUP_GUIDE.md) - Installation instructions
   - [QUICKSTART.md](./QUICKSTART.md) - Quick start guide
   - [ARCHITECTURE.md](./ARCHITECTURE.md) - System architecture

---

## Useful Commands Reference

```bash
# Start backend
start_backend.bat

# Start frontend
start_frontend.bat

# Run health check
python backend\scripts\health_check.py

# Run initial scrape
python backend\scripts\initial_scrape.py

# Activate virtual environment
call venv\Scripts\activate

# Install/update dependencies
pip install -r backend\requirements.txt

# Check what's running on port 8000
netstat -ano | findstr :8000

# View recent logs (PowerShell)
Get-Content backend\logs\app.log -Tail 50
```
