from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
from bs4 import BeautifulSoup
from sentence_transformers import SentenceTransformer
import tiktoken
import numpy as np

app = FastAPI(title="HTML Chunk Search API")

# Allow frontend (React) to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production, replace "*" with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and tokenizer
model = SentenceTransformer('all-MiniLM-L6-v2')
enc = tiktoken.get_encoding("cl100k_base")

class SearchRequest(BaseModel):
    url: str
    query: str

def text_to_token_chunks(text, max_tokens=500):
    tokens = enc.encode(text)
    chunks = []
    i = 0
    while i < len(tokens):
        chunk_tokens = tokens[i:i + max_tokens]
        chunk_text = enc.decode(chunk_tokens)
        chunks.append(chunk_text)
        i += max_tokens
    return chunks

@app.post("/search")
async def search(req: SearchRequest):
    # ✅ Add browser-like User-Agent header
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/117.0 Safari/537.36"
        )
    }

    try:
        res = requests.get(req.url, headers=headers, timeout=10)
        res.raise_for_status()
    except Exception as e:
        return {"error": f"Failed to fetch URL: {e}"}

    soup = BeautifulSoup(res.content, "html.parser")

    # Remove scripts/styles
    for s in soup(["script", "style", "noscript"]):
        s.extract()

    # Extract text from tags
    raw_texts = []
    for tag in soup.find_all(['p', 'h1', 'h2', 'h3', 'li', 'div']):
        txt = tag.get_text(" ", strip=True)
        if txt and len(txt.split()) > 5:
            raw_texts.append((txt, str(tag)))

    chunks = []
    for text, html in raw_texts:
        small_chunks = text_to_token_chunks(text)
        for c in small_chunks:
            chunks.append({"text": c, "html": html})

    if not chunks:
        return {"error": "No valid text chunks found."}

    # Generate embeddings
    texts = [c["text"] for c in chunks]
    embeddings = model.encode(texts, convert_to_numpy=True)
    query_emb = model.encode([req.query], convert_to_numpy=True)[0]

    # Cosine similarity
    sim = np.dot(embeddings, query_emb) / (
        np.linalg.norm(embeddings, axis=1) * np.linalg.norm(query_emb)
    )
    top_idx = np.argsort(sim)[::-1][:10]

    results = []
    for i in top_idx:
        results.append({
            "html": chunks[i]["html"],
            "text": chunks[i]["text"],
            "score": float(sim[i])
        })

    return {"results": results}
