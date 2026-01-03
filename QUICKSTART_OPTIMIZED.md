# GTU Chatbot - Quick Start Guide

## ✅ NumPy Compatibility Fixed

The NumPy 2.0 compatibility issue has been resolved. NumPy 1.26.4 is now installed.

---

## How to Run the Optimized Backend

### Option 1: Using Optimized Batch File (Recommended)

```bash
start_backend_optimized.bat
```

**Features:**
- Production-optimized uvicorn settings
- Multi-worker support (2 workers)
- Better concurrency handling

### Option 2: Direct Uvicorn Command

```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Option 3: Python Command

```bash
cd backend
python main.py
```

---

## Testing the Optimizations

### Quick Test (Fast validation)

```bash
cd backend
python tests/quick_test.py
```

**Tests:**
- Cache functionality
- GTU relevance detection
- Response times

### Full Benchmark (Comprehensive)

```bash
cd backend
python tests/benchmark_response_time.py
```

**Tests 10 queries:**
- Cold cache performance
- Warm cache performance
- Cache speedup calculation

### Relevance Filter Test

```bash
cd backend
python tests/test_relevance_filter.py
```

**Validates:**
- GTU question detection
- Non-GTU question filtering
- Apologetic response

---

## Database Management (Optional)

### Analyze Database

```bash
cd backend
python scripts/db_analyzer.py
```

**Shows:**
- Document counts
- Duplicates
- Low-quality documents

### Clean Database

```bash
cd backend
python scripts/db_cleanup.py
```

**Removes:**
- Duplicate documents
- Low-quality content
- Missing metadata entries

---

## Start Frontend

```bash
start_frontend.bat
```

Then open: http://localhost:3000

---

## Performance Expectations

| Query Type | Response Time |
|-----------|---------------|
| First-time GTU query | 3-5 seconds |
| Repeated query (cached) | <0.1 seconds |
| Non-GTU query | <0.1 seconds |

**Before optimization:** ~30 seconds  
**After optimization:** 3-5 seconds (6-10x faster!)

---

## Troubleshooting

### Backend won't start?

1. Make sure Ollama is running
2. Activate virtual environment: `venv\Scripts\activate`
3. Check logs in `logs/app.log`

### Slow responses?

1. Run database analyzer to check for duplicates
2. Run database cleanup if needed
3. Check cache is working (repeat same query)

### Import errors?

Reinstall dependencies:
```bash
pip install -r backend/requirements.txt
```

---

## What Changed

See [`walkthrough.md`](file:///C:/Users/Lenovo/.gemini/antigravity/brain/1fa4d1dc-1b02-4bde-a2eb-8b3e8907d1f3/walkthrough.md) for complete details.

**Key optimizations:**
- ⚡ Query caching
- 🎯 Query classification
- 🚫 GTU relevance filtering  
- 📉 Optimized vector search
- 🚀 Production uvicorn config
