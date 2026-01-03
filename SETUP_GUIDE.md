# 🚀 GTU Virtual Assistant - Complete Setup Guide

## Prerequisites Check

Before starting, make sure you have:
- ✅ Python 3.8+ installed
- ✅ Node.js v22+ and npm installed  
- ✅ Ollama installed ([Download here](https://ollama.ai))
- ✅ 8GB RAM minimum

---

## Step-by-Step Setup (पूरी Setup करें)

### Step 1: Install Ollama Model (पहले Ollama Install करें)

**IMPORTANT**: आपको पहले Ollama software install करना होगा और फिर Phi-3 Mini model download करना होगा।

```bash
# First install Ollama from https://ollama.ai
# Then run:
ollama pull phi3:mini
```

यह 2.3GB model download करेगा। Internet speed के हिसाब से 5-15 minutes लग सकते हैं।

---

### Step 2: Install Backend Dependencies (Backend Setup)

```bash
# Go to project directory
cd GTU-POC2

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install backend dependencies
cd backend
pip install -r requirements.txt
cd ..
```

---

### Step 3: Setup Environment File (.env बनाएं)

```bash
# Copy the example env file
copy backend\.env.example backend\.env
```

Your `.env` file should have:
```
OLLAMA_MODEL=phi3:mini
OLLAMA_BASE_URL=http://localhost:11434
VECTOR_DB_PATH=./data/chromadb
```

---

### Step 4: Run Initial Scraping (पहली बार Data जोड़ें)

```bash
# Make sure you're in the backend folder
cd backend
python scripts\initial_scrape.py
cd ..
```

यह GTU websites से data scrape करके ChromaDB में save करेगा।

---

### Step 5: Install Frontend Dependencies (Already Done! ✅)

Frontend dependencies already installed (159 packages).

---

## 🎯 Running the Application (App चलाएं)

### Method 1: Using Batch Scripts (आसान तरीका)

**Terminal 1 - Backend:**
```bash
start_backend.bat
```

**Terminal 2 - Frontend:**
```bash
start_frontend.bat
```

### Method 2: Manual Commands

**Terminal 1 - Backend:**
```bash
venv\Scripts\activate
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

---

## 📱 Access the Application

1. **Frontend (React UI)**: http://localhost:3000
   - Beautiful gradient UI
   - Chat with typing effect
   - Source citations
   
2. **Backend API Docs**: http://localhost:8000/docs
   - Swagger UI for testing APIs
   - All endpoints documented

---

## Common Issues & Solutions (समस्याएं और समाधान)

### Issue 1: Ollama Not Running
```
Error: Connection refused to http://localhost:11434
```

**Solution:**
```bash
# Start Ollama service
ollama serve
```

### Issue 2: Model Not Found
```
Error: Model 'phi3:mini' not found
```

**Solution:**
```bash
ollama pull phi3:mini
```

### Issue 3: Port Already in Use
```
Error: Port 8000 already in use
```

**Solution:**
Edit `backend/.env`:
```
API_PORT=8001
```

### Issue 4: No Documents Scraped
```
Warning: 0 documents scraped
```

**Solution:**
- Check internet connection
- GTU website may be down
- System will use static knowledge base as fallback

### Issue 5: Frontend Not Loading
```
Module not found errors
```

**Solution:**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

---

## 🎨 Features in the React UI

### Beautiful Design Elements:
- ✨ Animated gradient background with floating blobs
- 🔮 Glassmorphism effects (frosted glass)
- 🌈 Gradient text and buttons
- 💫 Smooth animations with Framer Motion
- 📱 Fully responsive (mobile + desktop)

### Functional Features:
- 💬 Real-time streaming chat
- 📚 Expandable source citations
- ⚡ Health check & DB statistics
- 🔗 Quick links to GTU portals
- 🗑️ Clear chat history
- ⌨️ Keyboard shortcuts (Enter to send)

---

## 📊 Testing the Application

### Test 1: Ask about Results
```
Question: How do I check my GTU exam results?
Expected: Step-by-step instructions with link to gturesults.in
```

### Test 2: Ask about Admissions
```
Question: What are the eligibility criteria for B.Tech?
Expected: GUJCET/JEE Main requirements
```

### Test 3: Ask about Notifications
```
Question: What are the latest GTU notifications?
Expected: Recent scraped notifications with dates
```

### Test 4: Check Health
```
Click "Check Health" in sidebar
Expected: ✅ Backend Healthy with document count
```

---

## ✅ Verifying the Server is Running

### Understanding Terminal Output

When you start the backend server, the terminal output may appear truncated or "frozen" on Windows. **This is normal!** The server is actually running correctly.

#### Expected Startup Sequence (10-30 seconds):

1. **Initial startup:**
   ```
   INFO:     Will watch for changes in these directories...
   INFO:     Started reloader process [PID]
   ```

2. **Loading embedding model (~5-10 seconds):**
   ```
   INFO - Loading embedding model: all-MiniLM-L6-v2
   ```

3. **Initializing ChromaDB (~2-5 seconds):**
   ```
   INFO - Initializing ChromaDB at: ./data/chromadb
   INFO - ChromaDB initialized successfully
   ```

4. **Starting scheduler:**
   ```
   INFO - Scraping scheduler started
   ```

5. **Server ready (THIS IS THE KEY MESSAGE):**
   ```
   INFO:     Application startup complete.
   INFO:     Uvicorn running on http://0.0.0.0:8000
   ```

> **⚠️ IMPORTANT:** On Windows PowerShell, the terminal may wrap text strangely or show only partial output. As long as you see "Application startup complete" (even if truncated), the server is running!

### Quick Verification Methods

#### Method 1: Using the Health Check Script

Run this in a **NEW terminal window** while the server is running:

```bash
cd c:\Users\Lenovo\Desktop\GTU-POC2
call venv\Scripts\activate
python backend\scripts\health_check.py
```

This will show you color-coded status of all components.

#### Method 2: Open API Documentation in Browser

Simply visit: **http://localhost:8000/docs**

If the page loads with the Swagger UI, your server is running correctly!

#### Method 3: Use Python to Test

In a **NEW terminal window**:

```bash
python -c "import requests; r = requests.get('http://localhost:8000/api/health'); print('Status:', r.status_code); print(r.json())"
```

Expected output: `Status: 200` with health information.

#### Method 4: Check if Port is Listening

```powershell
netstat -ano | findstr :8000
```

If you see output with "LISTENING", the server is running.

### Common Terminal Issues

| What You See | What It Means | Action |
|-------------|---------------|--------|
| Output stops after "Started reloader process" | Normal - model loading (wait 10-30 sec) | ✅ Wait patiently |
| Text is wrapped/truncated strangely | Windows terminal display issue | ✅ Server is likely working - verify using methods above |
| "Application startup complete" visible | Server is ready! | ✅ All good |
| Python error traceback | Actual error occurred | ❌ Check [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) |

### If Server Doesn't Start

If after 60 seconds you don't see "Application startup complete" OR get error messages:

1. **Check the logs:**
   ```bash
   type backend\logs\app.log
   ```

2. **Run health check:**
   ```bash
   python backend\scripts\health_check.py
   ```

3. **Check Ollama is running:**
   ```bash
   ollama list
   ```

4. **Consult troubleshooting guide:**
   See [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) for solutions



## 🛠️ Development Commands

### Backend
```bash
# Run backend in development mode
cd backend
python main.py

# Run initial scraping
python scripts\initial_scrape.py

# Check logs
type logs\app.log
```

### Frontend
```bash
# Start dev server
cd frontend
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

---

## 📦 Project Structure

```
GTU-POC2/
├── backend/                 # FastAPI backend
│   ├── api/routes/         # API endpoints
│   ├── services/           # RAG, LLM, Vector DB services
│   ├── scrapers/           # Web scrapers
│   └── main.py             # FastAPI app
│
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # UI components
│   │   ├── hooks/          # Custom hooks
│   │   ├── services/       # API client
│   │   └── App.jsx         # Main app
│   └── package.json
│
├── data/chromadb/          # Vector database
├── logs/                   # Application logs
├── start_backend.bat       # Start backend
└── start_frontend.bat      # Start frontend
```

---

## 🎓 How It Works (कैसे काम करता है)

1. **User types question** → Frontend
2. **Question sent to backend** → FastAPI API
3. **Embed question** → SentenceTransformer (384-dim vector)
4. **Search vector DB** → ChromaDB finds top-5 similar documents
5. **Build context** → RAG service combines documents
6. **Send to LLM** → Phi-3 Mini generates answer
7. **Stream response** → SSE back to frontend
8. **Display with typing effect** → React UI updates in real-time

---

## ⚡ Performance

- **First query**: ~5-8 seconds
- **Subsequent queries**: ~3-5 seconds
- **Memory usage**: ~4-5 GB RAM
- **Model size**: 2.3 GB (Phi-3 Mini)

---

## 📞 Support

If you face any issues:

1. Check logs: `backend/logs/app.log`
2. Verify all services are running:
   - Ollama: `ollama serve`
   - Backend: http://localhost:8000/api/health
   - Frontend: http://localhost:3000

---

## 🎉 You're Ready!

Now run:
1. `start_backend.bat` in one terminal
2. `start_frontend.bat` in another terminal
3. Open http://localhost:3000
4. Start chatting! 🚀

---

**Made with ❤️ for GTU Students**
