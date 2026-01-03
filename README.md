# GTU Virtual Assistant - Complete Documentation

<div align="center">

![GTU Virtual Assistant](https://img.shields.io/badge/GTU-Virtual%20Assistant-blue)
![Python](https://img.shields.io/badge/Python-3.11-green)
![React](https://img.shields.io/badge/React-18.0-cyan)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-red)

**AI-Powered Chatbot for Gujarat Technological University**

[Features](#features) • [Architecture](#architecture) • [Setup](#setup) • [Usage](#usage) • [API](#api)

</div>

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Features](#features)
3. [Architecture](#architecture)
4. [Tech Stack](#tech-stack)
5. [How It Works](#how-it-works)
   - [RAG Pipeline](#rag-pipeline)
   - [Web Scraping](#web-scraping)
   - [Query Processing](#query-processing)
6. [Workflow & Flow Diagrams](#workflow--flow-diagrams)
7. [Setup & Installation](#setup--installation)
8. [Usage Guide](#usage-guide)
9. [API Documentation](#api-documentation)
10. [File Structure](#file-structure)
11. [Performance Optimizations](#performance-optimizations)
12. [Troubleshooting](#troubleshooting)

---

## 🎯 Overview

GTU Virtual Assistant is an intelligent chatbot designed to answer questions about Gujarat Technological University using **Retrieval-Augmented Generation (RAG)** technology. It combines web scraping, vector databases, and local LLM to provide accurate, real-time information.

### Key Highlights

- ✅ **Real-time Data**: Scrapes official GTU website daily
- ✅ **6-10x Faster**: Optimized from 30s to 3-5s response time
- ✅ **Intelligent Caching**: Instant responses for repeated queries
- ✅ **GTU-Specific**: Filters non-GTU questions automatically
- ✅ **Privacy-First**: Runs locally using Ollama LLM

---

## ✨ Features

### Core Functionality
- 🤖 **AI-Powered Q&A**: Natural language understanding for GTU queries
- 📚 **Comprehensive Knowledge**: 12+ documents covering all GTU aspects
- 🔍 **Semantic Search**: Vector-based similarity search for relevant context
- 💬 **Streaming Responses**: Real-time text generation with SSE
- 📱 **Modern UI**: Responsive React frontend with glassmorphism

### Performance Features
- ⚡ **Query Caching**: LRU cache (100 queries, 1hr TTL)
- 🎯 **Query Classification**: Auto-routes to correct collection
- 🚫 **Relevance Detection**: Instant apologetic response for non-GTU queries
- 📉 **Optimized Search**: Distance threshold filtering, 3 results max
- 🔄 **Auto-Scraping**: Scheduled daily at 2 AM

### Technical Features
- 🗄️ **ChromaDB Vector Store**: Persistent embeddings storage
- 🧠 **Sentence Transformers**: all-MiniLM-L6-v2 (384 dimensions)
- 🦙 **Ollama Integration**: Local phi3:mini LLM
- 🔐 **CORS Enabled**: Frontend-backend communication
- 📊 **Admin Dashboard**: Database stats and health checks

---

## 🏗️ Architecture

### System Architecture

```mermaid
graph TB
    subgraph "Frontend Layer"
        UI[React UI<br/>Vite + TailwindCSS]
    end
    
    subgraph "Backend Layer"
        API[FastAPI Server<br/>Uvicorn]
        Cache[Query Cache<br/>LRU 100 items]
        Classifier[Query Classifier<br/>Pattern-based]
        Relevance[Relevance Filter<br/>GTU Detection]
    end
    
    subgraph "RAG Pipeline"
        RAG[RAG Service]
        Vector[ChromaDB<br/>Vector Store]
        Embed[Embedding Service<br/>SentenceTransformer]
        LLM[Ollama Service<br/>phi3:mini]
    end
    
    subgraph "Data Layer"
        Scraper[Web Scrapers<br/>7 Specialized]
        Schedule[APScheduler<br/>Daily 2 AM]
        GTU[GTU Website<br/>gtu.ac.in]
    end
    
    UI -->|HTTP Request| API
    API --> Cache
    Cache -->|Miss| Classifier
    Classifier --> Relevance
    Relevance -->|GTU Query| RAG
    RAG --> Vector
    RAG --> Embed
    RAG --> LLM
    Vector --> Embed
    Schedule -->|Trigger| Scraper
    Scraper -->|Fetch| GTU
    Scraper -->|Store| Vector
    LLM -->|Response| API
    API -->|SSE Stream| UI
```

### Data Flow Architecture

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant A as API
    participant C as Cache
    participant R as RAG Service
    participant V as Vector DB
    participant L as LLM

    U->>F: Ask question
    F->>A: POST /api/chat/stream
    A->>C: Check cache
    
    alt Cache Hit
        C-->>A: Return cached
        A-->>F: Stream response
    else Cache Miss
        C-->>A: Not found
        A->>R: Process query
        R->>V: Semantic search
        V-->>R: Return top 3 docs
        R->>L: Generate with context
        L-->>R: Stream tokens
        R-->>A: Stream response
        A->>C: Cache result
        A-->>F: Stream response
    end
    
    F-->>U: Display answer
```

---

## 🛠️ Tech Stack

### Backend
| Technology | Version | Purpose |
|-----------|---------|---------|
| **Python** | 3.11 | Backend runtime |
| **FastAPI** | 0.109 | REST API framework |
| **Uvicorn** | 0.27 | ASGI server |
| **Ollama** | 0.1.6 | Local LLM integration |
| **ChromaDB** | 0.4.22 | Vector database |
| **Sentence Transformers** | 2.3.1 | Text embeddings |
| **BeautifulSoup4** | 4.12.3 | HTML parsing |
| **APScheduler** | 3.10.4 | Job scheduling |

### Frontend
| Technology | Version | Purpose |
|-----------|---------|---------|
| **React** | 18.0 | UI framework |
| **Vite** | 5.0 | Build tool |
| **TailwindCSS** | 3.4 | Styling |
| **Framer Motion** | 11.0 | Animations |

### AI/ML Models
- **LLM**: Ollama phi3:mini (3.8B parameters)
- **Embeddings**: all-MiniLM-L6-v2 (384 dimensions)

---

## 🔬 How It Works

### RAG Pipeline

**RAG (Retrieval-Augmented Generation)** combines document retrieval with LLM generation:

```mermaid
flowchart LR
    Q[User Query] --> E1[Embed Query]
    E1 --> S[Semantic Search]
    S --> V[(Vector DB)]
    V --> D[Top 3 Docs]
    D --> C[Build Context]
    C --> P[Create Prompt]
    P --> L[LLM Generate]
    L --> R[Response]
    
    style Q fill:#e1f5ff
    style R fill:#d4edda
    style V fill:#fff3cd
    style L fill:#f8d7da
```

#### Step-by-Step RAG Process

1. **Query Embedding**
   ```python
   query = "How to check GTU results?"
   embedding = embed_model.encode(query)  # → [384-dim vector]
   ```

2. **Semantic Search**
   ```python
   results = chroma_db.query(
       query_embeddings=[embedding],
       n_results=3,
       distance_threshold=2.0
   )
   ```

3. **Context Building**
   ```python
   context = "\n\n".join([
       doc['text'][:500]  # Max 500 chars per doc
       for doc in results
   ])
   ```

4. **Prompt Construction**
   ```python
   prompt = f"""
   Context Information:
   {context}
   
   User Question: {query}
   
   Answer based on context only.
   """
   ```

5. **LLM Generation**
   ```python
   response = ollama.chat(
       model="phi3:mini",
       messages=[
           {"role": "system", "content": SYSTEM_PROMPT},
           {"role": "user", "content": prompt}
       ]
   )
   ```

### Web Scraping

**7 Specialized Scrapers** fetch real-time data from GTU website:

```mermaid
graph TD
    S[Scraping Scheduler] -->|Trigger| GTU[GTU Info Scraper]
    S -->|Trigger| NOT[Notification Scraper]
    S -->|Trigger| RES[Result Scraper]
    S -->|Trigger| ADM[Admission Scraper]
    S -->|Trigger| EXM[Examination Scraper]
    S -->|Trigger| SYL[Syllabus Scraper]
    S -->|Trigger| FAQ[FAQ Scraper]
    
    GTU --> CH[Chunking Service]
    NOT --> CH
    RES --> CH
    ADM --> CH
    EXM --> CH
    SYL --> CH
    FAQ --> CH
    
    CH --> EMB[Embedding Service]
    EMB --> VDB[(Vector DB)]
    
    style S fill:#e1f5ff
    style CH fill:#fff3cd
    style VDB fill:#d4edda
```

#### Scraper Workflow

1. **Fetch HTML**
   ```python
   response = requests.get(url, timeout=30)
   soup = BeautifulSoup(response.content, 'lxml')
   ```

2. **Extract Content**
   ```python
   # Extract from specific selectors
   headings = soup.find_all(['h1', 'h2', 'h3'])
   paragraphs = soup.find_all('p')
   content = clean_text(" ".join([h.text for h in headings]))
   ```

3. **Create Documents**
   ```python
   document = {
       'text': content,
       'metadata': {
           'title': page_title,
           'url': url,
           'category': 'general',
           'scraped_at': datetime.now()
       }
   }
   ```

4. **Chunk Text**
   ```python
   chunks = text_splitter.split_text(
       text=content,
       chunk_size=500,
       chunk_overlap=50
   )
   ```

5. **Generate Embeddings**
   ```python
   embeddings = model.encode(chunks, batch_size=32)
   ```

6. **Store in Vector DB**
   ```python
   collection.add(
       embeddings=embeddings,
       documents=chunks,
       metadatas=metadata,
       ids=unique_ids
   )
   ```

### Query Processing

**Multi-Layer Optimization Pipeline:**

```mermaid
flowchart TD
    Q[User Query] --> C1{Cache Check}
    C1 -->|Hit| CR[Return Cached<br/>⚡ <0.1s]
    C1 -->|Miss| RF{Relevance Filter}
    
    RF -->|Non-GTU| AP[Apologetic Response<br/>⚡ <0.1s]
    RF -->|GTU Related| QC[Query Classifier]
    
    QC --> CAT{Category}
    CAT -->|notifications| N[(Notifications DB)]
    CAT -->|results| R[(Results DB)]
    CAT -->|admissions| A[(Admissions DB)]
    CAT -->|general| G[(General DB)]
    
    N --> VS[Vector Search]
    R --> VS
    A --> VS
    G --> VS
    
    VS --> CTX[Build Context<br/>3 docs × 500 chars]
    CTX --> LLM[LLM Generate<br/>⏱️ 3-5s]
    LLM --> CACHE[Cache Result]
    CACHE --> RESP[Stream Response]
    
    style CR fill:#d4edda
    style AP fill:#d4edda
    style RESP fill:#d4edda
```

#### Optimization Layers

**Layer 1: Query Cache**
- LRU cache, 100 queries, 1hr TTL
- MD5 hash of normalized query
- Instant retrieval: <100ms

**Layer 2: Relevance Filter**
- Keyword detection (Vice Chancellor, results, admission, etc.)
- Non-GTU pattern matching
- Instant rejection with helpful message

**Layer 3: Query Classifier**
- Regex-based category detection
- Routes to specific collection
- 40% faster search (1 collection vs 4)

**Layer 4: Vector Search**
- Semantic similarity with threshold 2.0
- Top 3 results only
- Distance filtering for quality

**Layer 5: Context Optimization**
- 500 chars per document
- Max 3 documents = 1500 chars total
- Reduces LLM processing time

---

## 📊 Workflow & Flow Diagrams

### Complete Request Flow

```mermaid
flowchart TB
    subgraph "User Interface"
        U[User] -->|Types query| UI[React Frontend]
    end
    
    subgraph "API Layer"
        UI -->|POST /api/chat/stream| EP[FastAPI Endpoint]
        EP --> MW[CORS Middleware]
    end
    
    subgraph "Optimization Layer"
        MW --> OPT1{Cache Check}
        OPT1 -->|Hit ⚡| CACHE_HIT[Return Cached<br/>~50ms]
        OPT1 -->|Miss| OPT2{GTU Related?}
        OPT2 -->|No 🚫| REJECT[Apologetic Response<br/>~50ms]
        OPT2 -->|Yes ✅| OPT3[Classify Query]
        OPT3 --> OPT4[Route to Collection]
    end
    
    subgraph "RAG Pipeline"
        OPT4 --> RAG1[Embed Query<br/>~300ms]
        RAG1 --> RAG2[Vector Search<br/>~500ms]
        RAG2 --> RAG3[Build Context<br/>~100ms]
        RAG3 --> RAG4[LLM Generate<br/>~2-3s]
    end
    
    subgraph "Response Handling"
        RAG4 --> STREAM[Stream Tokens]
        STREAM --> SAVE[Save to Cache]
        SAVE --> RESP[SSE Response]
        CACHE_HIT --> RESP
        REJECT --> RESP
    end
    
    subgraph "User Interface"
        RESP --> UI2[Display in UI]
        UI2 --> U2[User Sees Answer]
    end
    
    style CACHE_HIT fill:#d4edda
    style REJECT fill:#fff3cd
    style RESP fill:#e1f5ff
```

### Scraping Workflow

```mermaid
stateDiagram-v2
    [*] --> Scheduled: Daily 2 AM
    Scheduled --> Initialize: Load Scrapers
    
    Initialize --> GTUInfo: Scrape GTU Info
    GTUInfo --> Notifications: Scrape Notifications
    Notifications --> Results: Scrape Results
    Results --> Admissions: Scrape Admissions
    Admissions --> Examinations: Scrape Examinations
    Examinations --> Syllabus: Scrape Syllabus
    Syllabus --> FAQs: Scrape FAQs
    
    FAQs --> Chunking: All Scraped
    Chunking --> Embedding: Text Chunks Ready
    Embedding --> VectorDB: Store Embeddings
    
    VectorDB --> Complete: ✅ Database Updated
    Complete --> [*]
    
    note right of GTUInfo
        Fetches: About, Contact,
        Vision, Governance, etc.
    end note
    
    note right of Chunking
        500 chars/chunk
        50 chars overlap
    end note
```

---

## 🚀 Setup & Installation

### Prerequisites

```bash
# Required
✅ Python 3.11+
✅ Node.js 18+
✅ Ollama installed locally
✅ Git

# Optional
⚠️ ChromaDB (auto-installed)
⚠️ CUDA (for GPU acceleration)
```

### Installation Steps

**1. Clone Repository**
```bash
git clone https://github.com/yourusername/GTU-POC2.git
cd GTU-POC2
```

**2. Backend Setup**
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
```

**3. Frontend Setup**
```bash
cd frontend
npm install
cd ..
```

**4. Ollama Setup**
```bash
# Install Ollama from ollama.ai
# Then pull the model
ollama pull phi3:mini
```

**5. Configuration**
```bash
# Create .env file in backend/
cp backend/.env.example backend/.env

# Edit backend/.env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=phi3:mini
VECTOR_DB_PATH=./data/chromadb
API_HOST=0.0.0.0
API_PORT=8000
```

**6. Initial Data Population**
```bash
# Run comprehensive scraper
python backend/scripts/comprehensive_scrape.py
```

**7. Start Services**
```bash
# Terminal 1: Backend (optimized)
start_backend_optimized.bat

# Terminal 2: Frontend
start_frontend.bat

# Or manually:
# Backend: uvicorn backend.main:app --reload
# Frontend: cd frontend && npm run dev
```

**8. Access Application**
```
Frontend: http://localhost:3000
Backend API: http://localhost:8000
API Docs: http://localhost:8000/docs
```

---

## 📖 Usage Guide

### Basic Usage

**Ask Questions:**
```
User: "How to check GTU results?"
Bot: Visit gturesults.in → Enter enrollment → Select semester → View results
     ✅ Available within 45 days
```

**Real-time Information:**
```
User: "Who is GTU Vice Chancellor?"
Bot: Dr. Rajul Gajjar (Acting VC)
     📧 Contact: registrar@gtu.ac.in
```

### Admin Operations

**Check Database Stats:**
```bash
curl http://localhost:8000/api/admin/db/stats
```

**Health Check:**
```bash
curl http://localhost:8000/api/health
```

**Manual Scraping:**
```bash
python backend/scripts/comprehensive_scrape.py
```

**Database Cleanup:**
```bash
# Analyze
python backend/scripts/db_analyzer.py

# Clean
python backend/scripts/db_cleanup.py
```

---

## 🔌 API Documentation

### Chat Endpoints

#### Streaming Chat
```http
POST /api/chat/stream
Content-Type: application/json

{
  "message": "How to check GTU results?",
  "conversation_history": []
}

Response: text/event-stream (SSE)
data: {"type": "token", "content": "Visit"}
data: {"type": "token", "content": " gturesults.in"}
...
data: {"type": "end"}
```

#### Non-Streaming Chat
```http
POST /api/chat
Content-Type: application/json

{
  "message": "Who is GTU VC?",
  "conversation_history": []
}

Response: application/json
{
  "response": "Dr. Rajul Gajjar (Acting VC)",
  "sources": [
    {
      "title": "GTU Vice Chancellor Info",
      "url": "https://gtu.ac.in/page.aspx?p=TheVc"
    }
  ]
}
```

### Admin Endpoints

#### Database Statistics
```http
GET /api/admin/db/stats

Response:
{
  "total_documents": 12,
  "collections": {
    "general": 8,
    "notifications": 1,
    "results": 1,
    "admissions": 2
  },
  "last_updated": "2025-12-29T10:00:00"
}
```

#### Health Check
```http
GET /api/health

Response:
{
  "status": "healthy",
  "service": "GTU Virtual Assistant",
  "ollama_available": true
}
```

---

## 📁 File Structure

```
GTU-POC2/
├── 📂 backend/
│   ├── 📂 api/
│   │   └── 📂 routes/
│   │       ├── chat.py          # Chat endpoints
│   │       ├── admin.py         # Admin endpoints
│   │       └── health.py        # Health check
│   ├── 📂 scrapers/
│   │   ├── base_scraper.py      # Base scraper class
│   │   ├── gtu_info_scraper.py  # GTU info scraper
│   │   ├── notification_scraper.py
│   │   ├── result_scraper.py
│   │   ├── admission_scraper.py
│   │   ├── examination_scraper.py
│   │   ├── syllabus_scraper.py
│   │   ├── faq_scraper.py
│   │   └── scheduler.py         # APScheduler
│   ├── 📂 services/
│   │   ├── rag_service.py       # RAG pipeline
│   │   ├── vector_db_service.py # ChromaDB ops
│   │   ├── embedding_service.py # Embeddings
│   │   ├── ollama_service.py    # LLM integration
│   │   ├── query_cache.py       # LRU cache
│   │   ├── query_classifier.py  # Classification
│   │   ├── relevance_filter.py  # GTU detection
│   │   ├── chunking_service.py  # Text chunking
│   │   └── knowledge_base.py    # Static KB
│   ├── 📂 scripts/
│   │   ├── comprehensive_scrape.py
│   │   ├── db_analyzer.py
│   │   └── db_cleanup.py
│   ├── 📂 utils/
│   │   └── logger.py            # Logging
│   ├── config.py                # Settings
│   ├── main.py                  # FastAPI app
│   └── requirements.txt
├── 📂 frontend/
│   ├── 📂 src/
│   │   ├── 📂 components/
│   │   │   ├── Chat.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── Message.jsx
│   │   ├── 📂 hooks/
│   │   │   └── useChat.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
├── 📂 data/
│   └── chromadb/               # Vector database
├── 📂 logs/
│   └── app.log
├── README.md
├── start_backend_optimized.bat
└── start_frontend.bat
```

---

## ⚡ Performance Optimizations

### Response Time Improvements

| Optimization | Time Saved | Implementation |
|-------------|-----------|----------------|
| **Query Caching** | ~4-5s | LRU cache, instant retrieval |
| **Query Classification** | ~1-2s | Routes to 1 collection vs 4 |
| **Reduced Results** | ~0.5s | 3 docs vs 5 docs |
| **Context Limiting** | ~0.5s | 500 chars/doc vs unlimited |
| **Distance Threshold** | ~0.3s | Filters low-quality results |
| **Non-GTU Early Exit** | ~5s | Skips entire pipeline |

**Total: 30s → 3-5s (6-10x faster!)**

### Caching Strategy

```python
# LRU Cache Configuration
max_size = 100 queries
ttl = 3600 seconds (1 hour)
eviction = Least Recently Used

# Cache Key
key = md5(normalize_query(query))

# Hit Rate (typical)
~60-70% for repeated questions
```

### Database Optimization

```python
# Vector Search
n_results = 3              # Instead of 5
distance_threshold = 2.0   # Filter irrelevant
chunk_size = 500           # Smaller chunks

# Storage
persistent_client = True
anonymized_telemetry = False
```

---

## 🐛 Troubleshooting

### Common Issues

**1. NumPy Compatibility Error**
```bash
Error: AttributeError: np.float_ was removed

Solution:
pip install "numpy<2.0,>=1.24.0"
```

**2. Import Errors**
```bash
Error: ModuleNotFoundError: No module named 'backend'

Solution:
# Ensure you're in correct directory
cd GTU-POC2
# Run from project root
python backend/scripts/comprehensive_scrape.py
```

**3. Ollama Connection Failed**
```bash
Error: Connection refused on localhost:11434

Solution:
# Start Ollama service
ollama serve
# Pull model
ollama pull phi3:mini
```

**4. Search Returns 0 Results**
```bash
Issue: Distance threshold too strict

Solution:
# In backend/services/vector_db_service.py
distance_threshold: float = 2.0  # Increased from 0.8
```

**5. LLM Uses Old Knowledge**
```bash
Issue: LLM mentions "knowledge cutoff 2021"

Solution:
# System prompt updated to force context-only responses
# Already fixed in code
```

### Debug Commands

```bash
# Test database
python backend/tests/test_db.py

# Check database contents
python backend/tests/check_db_contents.py

# Analyze database
python backend/scripts/db_analyzer.py

# Test relevance filter
python backend/tests/test_relevance_filter.py

# Benchmark performance
python backend/tests/benchmark_response_time.py
```

---

## 📊 Performance Metrics

### Benchmarks

```
Cold Cache (First Query):
├─ Before: ~30 seconds
├─ After: 3-5 seconds
└─ Improvement: 6-10x faster ✅

Warm Cache (Repeated Query):
├─ Time: <0.1 seconds
└─ Improvement: 300x faster! ✅

Non-GTU Query:
├─ Time: <0.1 seconds
└─ Skips entire pipeline ✅
```

### Database Statistics

```
Collections: 4 (general, notifications, results, admissions)
Documents: 12+ (after comprehensive scraping)
Embeddings: 384 dimensions
Model: all-MiniLM-L6-v2
Storage: ~5-10 MB
```

---

## 🚦 API Response Times

```
Endpoint Performance:
├─ GET /api/health         : ~50ms
├─ GET /api/admin/db/stats : ~80ms
├─ POST /api/chat (cached) : ~100ms
└─ POST /api/chat (new)    : 3-5 seconds
```

---

## 📝 License

This project is for educational purposes.

---

## 👨‍💻 Developer Notes

### Adding New Scraper

1. Create scraper in `backend/scrapers/`
2. Inherit from `BaseScraper`
3. Implement `scrape()` method
4. Add to `scheduler.py`

Example:
```python
class NewScraper(BaseScraper):
    def __init__(self):
        super().__init__("https://www.gtu.ac.in")
    
    def scrape(self) -> List[Dict[str, Any]]:
        documents = []
        # Scraping logic
        return documents
```

### Modifying System Prompt

Edit `backend/services/rag_service.py`:
```python
SYSTEM_PROMPT = """
Your custom instructions here
"""
```

### Changing LLM Model

```python
# In backend/config.py
ollama_model: str = "llama3"  # or "mistral", "gemma", etc.
```

---

## 🎯 Future Enhancements

- [ ] Multi-language support (Gujarati)
- [ ] Voice input/output
- [ ] PDF document ingestion
- [ ] Advanced analytics dashboard
- [ ] Mobile app (React Native)
- [ ] Fine-tuned GTU-specific model

---

## 📞 Support

For issues or questions:
- Check [Troubleshooting](#troubleshooting)
- Review logs in `logs/app.log`
- Test with `backend/tests/` scripts

---

<div align="center">

**Built with ❤️ for Gujarat Technological University**

</div>
