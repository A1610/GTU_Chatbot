# GTU Virtual Assistant - Architecture Documentation

## System Overview

The GTU Virtual Assistant is built on a modern RAG (Retrieval-Augmented Generation) architecture that combines web scraping, vector search, and local LLM to provide accurate, real-time information about Gujarat Technological University.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    GTU Official Websites                    │
│  ├─ https://www.gtu.ac.in        (Main site)               │
│  ├─ https://www.gturesults.in    (Results portal)          │
│  └─ https://student.gtu.ac.in    (Student portal)          │
└────────────────────────┬────────────────────────────────────┘
                         │ Scheduled Scraping (2 AM daily)
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Web Scraping Layer                       │
│  ├─ NotificationScraper   (Circulars & announcements)      │
│  ├─ ResultScraper         (Exam results & schedules)       │
│  ├─ AdmissionScraper      (Admission information)          │
│  └─ APScheduler           (Automated scheduling)           │
└────────────────────────┬────────────────────────────────────┘
                         │ Raw HTML → Structured Data
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  Data Processing Layer                      │
│  ├─ Text Cleaning        (Remove noise, normalize)         │
│  ├─ Chunking Service     (Split into 500-char chunks)      │
│  └─ Metadata Extraction  (Title, date, URL, category)      │
└────────────────────────┬────────────────────────────────────┘
                         │ Cleaned Text Chunks
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Embedding Layer                          │
│  Model: all-MiniLM-L6-v2 (SentenceTransformers)            │
│  - Input: Text chunks                                       │
│  - Output: 384-dimensional vectors                          │
│  - Batch processing for efficiency                          │
└────────────────────────┬────────────────────────────────────┘
                         │ Vector Embeddings
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                  Vector Database (ChromaDB)                 │
│  Collections:                                               │
│  ├─ gtu_notifications  (Circulars, announcements)          │
│  ├─ gtu_results        (Exam results, schedules)           │
│  ├─ gtu_admissions     (Admission info, eligibility)       │
│  └─ gtu_general        (Miscellaneous GTU info)            │
│                                                             │
│  Features:                                                  │
│  - Persistent storage                                       │
│  - Cosine similarity search                                 │
│  - Metadata filtering                                       │
└────────────────────────┬────────────────────────────────────┘
                         │ Query Time
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      RAG Pipeline                           │
│  1. User Query → Query Embedding                            │
│  2. Semantic Search → Top-5 Relevant Chunks                 │
│  3. Context Building → Formatted Context String             │
│  4. Prompt Engineering → System + Context + Query           │
└────────────────────────┬────────────────────────────────────┘
                         │ Enhanced Prompt
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    LLM Layer (Ollama)                       │
│  Model: Phi-3 Mini (3.8B parameters)                        │
│  - Optimized for 8GB RAM                                    │
│  - Fast inference (~3-5 seconds)                            │
│  - Streaming token generation                               │
│  - Context window: 4K tokens                                │
└────────────────────────┬────────────────────────────────────┘
                         │ Generated Tokens
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Backend                          │
│  Endpoints:                                                 │
│  ├─ POST /api/chat/stream    (Streaming SSE)               │
│  ├─ POST /api/chat           (Non-streaming)               │
│  ├─ POST /api/admin/scrape/trigger                         │
│  ├─ GET  /api/admin/db/stats                               │
│  └─ GET  /api/health/*                                      │
│                                                             │
│  Features:                                                  │
│  - CORS middleware                                          │
│  - Async/await support                                      │
│  - Pydantic validation                                      │
│  - Server-Sent Events (SSE)                                 │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP/SSE
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                   Streamlit Frontend                        │
│  - Chat interface with conversation history                 │
│  - Real-time streaming display                              │
│  - Source citations below responses                         │
│  - GTU-themed UI (blue/white)                               │
│  - Sidebar tools (health check, DB stats)                   │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Web Scraping Layer

**Technologies**: BeautifulSoup4, Requests, APScheduler

**Process**:
1. Scheduler triggers at 2 AM daily
2. Each scraper fetches target GTU pages
3. HTML parsed using BeautifulSoup
4. Relevant data extracted (titles, dates, links)
5. Data cleaned and normalized
6. Stored with metadata (category, source URL)

**Error Handling**:
- Retry logic (up to 3 attempts)
- Rate limiting (2-second delay)
- Graceful degradation if scraping fails
- Fallback to static knowledge base

### 2. Text Chunking

**Goal**: Split large documents into semantic chunks for better retrieval

**Algorithm**:
- Chunk size: 500 characters
- Overlap: 50 characters  
- Smart splitting at sentence boundaries (., !, ?)
- Metadata preserved in each chunk

**Example**:
```
Original Document: "GTU was established in 2007. It is located in Ahmedabad..."
↓
Chunk 1: "GTU was established in 2007. It is located in Ahmedabad..."
Chunk 2: "...Ahmedabad. The university offers undergraduate programs..."
```

### 3. Embedding Model

**Model**: `all-MiniLM-L6-v2`
- **Size**: 80MB
- **Dimensions**: 384
- **Speed**: ~2000 sentences/second on CPU
- **Quality**: Optimized for semantic similarity

**Process**:
```python
text = "How do I check GTU results?"
embedding = model.encode(text)  # → [0.12, -0.45, 0.67, ...]  (384 dims)
```

### 4. Vector Database (ChromaDB)

**Why ChromaDB?**
- ✅ Local, no external dependencies
- ✅ Beginner-friendly API
- ✅ Persistent storage
- ✅ Fast cosine similarity search

**Collections Structure**:
```
gtu_notifications/
├─ Document 1: "New exam schedule released..."
├─ Document 2: "Holiday announcement for..."
└─ ...

gtu_results/
├─ Document 1: "Results declared for Sem 5..."
└─ ...
```

**Search Process**:
1. Convert query to embedding
2. Calculate cosine similarity with all stored embeddings
3. Return top-K most similar documents
4. Include metadata (title, URL, date)

### 5. RAG Service

**Purpose**: Bridge vector search and LLM generation

**Workflow**:
```python
# 1. User query
query = "What are the eligibility criteria for MBA?"

# 2. Search vector DB
results = vector_db.search(query, n_results=5)

# 3. Build context
context = """
Source 1: MBA Admission Requirements
To be eligible for GTU MBA, candidates must have...

Source 2: Entrance Exams for MBA
Accepted exams: CAT, MAT, CMAT...
"""

# 4. Create enhanced prompt
prompt = f"""
Context: {context}

User Question: {query}

Provide accurate answer using context.
"""

# 5. LLM generates response
response = llm.generate(prompt)
```

### 6. Ollama LLM Service

**Model**: Phi-3 Mini (3.8B parameters)

**Why Phi-3 Mini?**
- ✅  Only 2.3GB model size
- ✅ Runs on 8GB RAM
- ✅ Fast inference (3-5 sec)
- ✅ High quality for chatbots

**Streaming Process**:
```python
async for token in llm.stream(prompt):
    yield token  # Send immediately to frontend
```

### 7. FastAPI Backend

**Key Features**:
- **Async/Await**: Handle multiple requests concurrently
- **SSE Streaming**: Real-time token-by-token responses
- **Pydantic**: Automatic request/response validation
- **CORS**: Allow frontend on different port

**Example SSE Response**:
```
data: {"type": "sources", "data": [...]}

data: {"type": "content", "data": "To"}

data: {"type": "content", "data": " check"}

data: {"type": "content", "data": " your"}

data: {"type": "done"}
```

### 8. Streamlit Frontend

**UI Components**:
- **Chat input**: User types questions
- **Message history**: Scrollable conversation
- **Typing effect**: Word-by-word appearance
- **Source citations**: Expandable references
- **Sidebar tools**: Health checks, DB stats

## Data Flow Example

**User Query**: *"How do I check my GTU exam results?"*

```
1. Frontend → POST /api/chat/stream {"message": "How do..."}

2. Backend → Embed query using SentenceTransformer
   embedding = [0.23, -0.45, 0.12, ...]

3. Backend → Search ChromaDB
   results = [
     {doc: "Visit gturesults.in...", similarity: 0.89},
     {doc: "Enter enrollment number...", similarity: 0.82}
   ]

4. Backend → Build context
   context = "Source 1: Visit gturesults.in\nSource 2: Enter enrollment..."

5. Backend → LLM generates with context
   Phi-3: "To check your GTU exam results:\n1. Visit https://www.gturesults.in..."

6. Backend → Stream tokens via SSE
   data: {"type": "content", "data": "To"}
   data: {"type": "content", "data": " check"}
   ...

7. Frontend → Display with typing effect
   "To check your..."  (updating in real-time)
```

## Tech Stack Justification

| Component | Choice | Reason |
|-----------|--------|--------|
| **Backend** | FastAPI | Modern, async, auto-docs, fast |
| **Frontend** | Streamlit | Pure Python, fast prototyping, no HTML/CSS |
| **LLM** | Phi-3 Mini | Small size, fast, works on 8GB RAM |
| **Vector DB** | ChromaDB | Local, simple API, no setup |
| **Embeddings** | all-MiniLM-L6-v2 | Fast, lightweight, good quality |
| **Scraping** | BeautifulSoup | Simple, reliable, handles most sites |
| **Scheduler** | APScheduler | Python-native, cron-like syntax |

## Performance Characteristics

- **First Query** (cold start): ~5-8 seconds
- **Subsequent Queries**: ~3-5 seconds
- **Scraping Time**: ~30-60 seconds
- **Vector Search**: <100ms
- **Embedding Generation**: ~50ms per query

## Scalability Considerations

**Current POC** (8GB RAM):
- ✅ Handles single user
- ✅ ~1000 documents in vector DB
- ✅ No authentication needed

**Production (16GB+ RAM)**:
- Add Redis caching
- Use gunicorn workers
- Implement rate limiting
- Add user authentication
- Scale to 10K+ documents

## Security

**Current POC**:
- ⚠️ CORS open to localhost
- ⚠️ No authentication
- ⚠️ No rate limiting

**Production Recommendations**:
- JWT authentication
- Rate limiting (10 req/min)
- HTTPS everywhere
- Input sanitization
- Secrets management (Azure Key Vault)

---

**For more details, see source code comments and README.md**
