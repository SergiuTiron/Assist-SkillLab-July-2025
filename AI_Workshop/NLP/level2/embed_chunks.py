# embed_chunks.py (fixed for new Chroma versions)
import os, json
from openai import AzureOpenAI
from dotenv import load_dotenv
from tqdm import tqdm
import chromadb

# ✅ Use new ChromaDB PersistentClient
from chromadb import PersistentClient

# Load env vars
load_dotenv()
deployment = os.getenv("MODEL")

client = AzureOpenAI(
    api_key=os.getenv("API_KEY"),
    api_version="2024-02-01",
    azure_endpoint=os.getenv("ENDPOINT")
)

# Load chunks
with open("data/chunks_music.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

# ✅ NEW: Initialize ChromaDB client
chroma_client = PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="music_chunks")

# Embed and index
batch_size = 10
for i in tqdm(range(0, len(chunks), batch_size), desc="Embedding"):
    batch = chunks[i:i+batch_size]
    texts = [c["text"] for c in batch]
    ids = [c["id"] for c in batch]

    response = client.embeddings.create(input=texts, model=deployment)
    embeddings = [r.embedding for r in response.data]

    collection.add(documents=texts, embeddings=embeddings, ids=ids)

print("✅ Done embedding chunks into ChromaDB.")
