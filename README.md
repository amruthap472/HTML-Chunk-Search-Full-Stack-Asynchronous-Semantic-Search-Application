# HTML Chunk Search – Smarter.Codes Test

##  Overview
A full-stack asynchronous application that fetches webpage HTML, splits it into chunks, and performs semantic search to retrieve the top relevant results.

---

##  Tech Stack
**Frontend:** React (Vite) + TailwindCSS  
**Backend:** FastAPI (Python)  
**Async Tools:** aiohttp, BeautifulSoup  
**Embedding (optional):** sentence-transformers + FAISS/Weaviate  

---

##  Setup & Run Instructions

###  Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate     # (Windows)
# or: source venv/bin/activate  (Mac/Linux)
pip install fastapi uvicorn requests beautifulsoup4 sentence-transformers tiktoken numpy
uvicorn app:app --reload

Runs at: http://127.0.0.1:8000

cd frontend
npm install
npm run dev

Runs at: http://localhost:5173

API Endpoint
POST /search

Request Body:

{
  "url": "https://en.wikipedia.org/wiki/Artificial_intelligence",
  "query": "history"
}


Response Example:

{
  "results": [
    {
      "text": "Artificial intelligence is ...",
      "score": 0.89
    }
  ]
}

Folder Structure
html-chunk-search/
├── backend/
│   └── app.py
├── frontend/
│   └── src/App.jsx
├── README.md
└── HTML_Chunk_Search_SmarterCodes_Deck.pptx

Prerequisites

Python 3.10+

Node.js 18+

npm 9+

Internet connection (for fetching pages)

How It Works

User submits a URL and a query via the frontend.

Backend fetches the HTML asynchronously.

Content is cleaned, chunked (≤500 tokens).

Semantic similarity is computed between query and chunks.

The top 10 chunks are returned with scores.

Future Enhancements

Integrate vector DB (Milvus/Weaviate) for persistent storage.

Add query term highlighting in results.

Support multiple URLs at once.

Improve ranking with contextual embeddings.

Author:
AMRUTHA P 
+91 7795450607 
amruthap472@gmail.com 
www.linkedin.com/in/amrutha-p-988818222 
MYSORE KARNATAKA -570008 
Full Stack Developer Assignment – Smarter.Codes
