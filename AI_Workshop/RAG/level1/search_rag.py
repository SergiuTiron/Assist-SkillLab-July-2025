"""
RAG Q&A using local MiniLM embeddings + Azure GPT.
Loads rag_embeddings.pkl generated above.
"""
import os
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential

# ---------- 1. Load env ----------
load_dotenv()
ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_KEY  = os.getenv("AZURE_OPENAI_KEY")
MODEL    = os.getenv("AZURE_OPENAI_MODEL_NAME")   # chat deployment name

# ---------- 2. Load vector space ----------
with open("rag_embeddings.pkl", "rb") as f:
    data = pickle.load(f)

chunks  = data["chunks"]
vectors = np.asarray(data["embeddings"], dtype=np.float32)   # (N, 384)

# ---------- 3. Load same embedding model ----------
embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def retrieve(query, k=5):
    q_vec = embedder.encode([query])[0]
    sims  = np.dot(vectors, q_vec) / (np.linalg.norm(vectors, axis=1) * np.linalg.norm(q_vec))
    idxs  = sims.argsort()[::-1][:k]
    return [chunks[i] for i in idxs]

# ---------- 4. Azure chat client ----------
chat = ChatCompletionsClient(
    endpoint=ENDPOINT,
    credential=AzureKeyCredential(API_KEY),
    api_version="2024-05-01-preview",
)

def rag_answer(question):
    ctx_chunks = retrieve(question, k=5)
    context = "\n\n".join(ctx_chunks)

    # safety: if nothing retrieved, warn user
    if not context.strip():
        return "⚠️ Nu am găsit informații relevante în materialele PDF."

    prompt = (
        "You are a course assistant. Answer **only** with information "
        "contained in the context. If the answer is absent, say “Nu știu”.\n\n"
        f"Context:\n{context}\n\nÎntrebare: {question}"
    )

    resp = chat.complete(
        model=MODEL,
        messages=[SystemMessage(content="You are a helpful assistant."),
                  UserMessage(content=prompt)],
        max_tokens=512,
        temperature=0.3,
        top_p=0.95,
    )
    return resp.choices[0].message.content.strip()

# ---------- 5. CLI loop ----------
while True:
    q = input("\nÎntrebare (sau 'exit'): ").strip()
    if q.lower() in {"exit", "quit"}:
        break
    print("\n📚 Răspuns:\n", rag_answer(q))
