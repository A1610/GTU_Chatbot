# Quick Start - GTU Virtual Assistant

## ⚠️ Before Running ANYTHING:

### Step 1: Activate Virtual Environment (बहुत जरूरी!)

```powershell
# Go to project root
cd C:\Users\Lenovo\Desktop\GTU-POC2

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# If above doesn't work, try:
.\venv\Scripts\activate.bat
```

You should see `(venv)` at the start of your terminal prompt.

---

### Step 2: Install Backend Dependencies

```powershell
# Make sure venv is activated first!
cd backend
pip install -r requirements.txt
```

---

### Step 3: Create .env File

```powershell
# Copy the example
copy .env.example .env
```

---

### Step 4: Run Initial Scraping

```powershell
# Make sure you're in backend directory and venv is activated
python scripts\initial_scrape.py
```

**Note**: If some websites fail to scrape, that's okay! The system will use fallback knowledge base.

---

### Step 5: Start Backend

```powershell
# In backend directory with venv activated
python main.py
```

Should see: "Uvicorn running on http://0.0.0.0:8000"

---

### Step 6: Start Frontend (New Terminal)

```powershell
cd C:\Users\Lenovo\Desktop\GTU-POC2
cd frontend
npm run dev
```

Browser will auto-open to http://localhost:3000

---

## ✅ Checklist (यह सब confirm करें):

- [ ] Ollama installed and running (`ollama serve`)
- [ ] Phi-3 model downloaded (`ollama pull phi3:mini`) ✅ Done
- [ ] Virtual environment activated (you see `(venv)` in terminal)
- [ ] Backend dependencies installed
- [ ] .env file created
- [ ] Initial scraping completed (or at least attempted)
- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000

---

## 🔥 Common Errors:

### Error: "ModuleNotFoundError: No module named 'requests'"
**Fix**: Activate venv and install dependencies
```powershell
.\venv\Scripts\activate.bat
cd backend
pip install -r requirements.txt
```

### Error: "Execution Policy" when activating venv
**Fix**: Run PowerShell as Administrator and run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Error: "Ollama connection refused"
**Fix**: Start Ollama service
```powershell
ollama serve
```

---

## 📝 Summary of What You Need to Run:

**Terminal 1 (Backend):**
```powershell
cd C:\Users\Lenovo\Desktop\GTU-POC2
.\venv\Scripts\activate.bat
cd backend
python main.py
```

**Terminal 2 (Frontend):**
```powershell
cd C:\Users\Lenovo\Desktop\GTU-POC2\frontend
npm run dev
```

**Terminal 3 (Ollama - if not running):**
```powershell
ollama serve
```

---

**Then open**: http://localhost:3000 🚀
