from fastapi import FastAPI, Body
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import faiss
import pandas as pd
import numpy as np
import os
import logging
import requests

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI()

# Enable CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "../frontend")
index_path = os.path.join(BASE_DIR, "index.faiss.2")
csv_path = os.path.join(BASE_DIR, "movie1.csv")

# Load FAISS index and CSV
logger.info("Loading FAISS index and CSV...")
try:
    index = faiss.read_index(index_path)
    logger.info(f"FAISS index loaded with {index.ntotal} vectors.")
except Exception as e:
    logger.error(f"Failed to load FAISS index: {e}")
    index = None

try:
    df = pd.read_csv(csv_path)
    logger.info(f"CSV loaded with {len(df)} rows.")

    # ✅ Clean out-of-range float values (inf, -inf, NaN)
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df = df.applymap(lambda x: x.item() if hasattr(x, "item") else x)  # convert NumPy types
    df = df.where(pd.notnull(df), None)  # convert NaNs to None for JSON safety

except Exception as e:
    logger.error(f"Failed to load CSV: {e}")
    df = pd.DataFrame()

# Embedding function using Ollama + LLaMA2
def get_embedding(text: str):
    try:
        response = requests.post(
            "http://localhost:11434/api/embeddings",
            json={"model": "llama2", "prompt": text}
        )
        embedding = response.json()["embedding"]
        return np.array(embedding, dtype="float32").reshape(1, -1)
    except Exception as e:
        logger.error(f"Embedding failed: {e}")
        return np.zeros((1, index.d), dtype="float32")  # fallback

# Pydantic model for POST body
class QueryRequest(BaseModel):
    query: str

# ✅ POST-based recommendation endpoint
@app.post("/recommend")
def recommend(request: QueryRequest):
    if index is None or df.empty:
        return {"error": "Backend not ready. Index or data missing."}

    emb = get_embedding(request.query)
    D, I = index.search(emb, 10)

    results = []
    for dist, i in zip(D[0], I[0]):
        idx = int(i)
        if 0 <= idx < len(df):
            row = df.iloc[idx]

            clean_row = {}
            for key, value in row.items():
                if isinstance(value, (np.integer, np.int64, np.int32)):
                    clean_row[key] = int(value)
                elif isinstance(value, (np.floating, np.float32, np.float64)):
                    val = float(value)
                    clean_row[key] = val if np.isfinite(val) else None
                elif isinstance(value, (np.bool_)):
                    clean_row[key] = bool(value)
                elif isinstance(value, float):
                    clean_row[key] = value if np.isfinite(value) else None
                else:
                    clean_row[key] = value

            similarity = float(dist)
            clean_row["similarity"] = similarity if np.isfinite(similarity) else None

            results.append(clean_row)

    return {"recommendations": results}
# Serve frontend HTML
@app.get("/")
def serve_frontend():
    html_path = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(html_path):
        return FileResponse(html_path)
    return {"error": "Frontend not found."}

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}