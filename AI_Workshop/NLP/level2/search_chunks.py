# search_chunks.py
import os
from dotenv import load_dotenv
from openai import AzureOpenAI
import chromadb
from chromadb import PersistentClient

# Load environment variables
load_dotenv()
deployment = os.getenv("MODEL")

client = AzureOpenAI(
    api_key=os.getenv("API_KEY"),
    api_version="2024-02-01",
    azure_endpoint=os.getenv("ENDPOINT")
)

# Initialize ChromaDB client
chroma_client = PersistentClient(path="./chroma_db")
collection = chroma_client.get_collection(name="music_chunks")

def embed_query(query):
    response = client.embeddings.create(input=[query], model=deployment)
    return response.data[0].embedding

def search(query, top_k=5):
    query_embedding = embed_query(query)
    results = collection.query(query_embeddings=[query_embedding], n_results=top_k)

    print(f"\nTop {top_k} results for: '{query}'\n")
    for i in range(len(results["documents"][0])):
        print(f"Rank {i+1}:")
        print(results["documents"][0][i])
        print("-" * 60)

if __name__ == "__main__":
    q = input("Enter your music query: ")
    search(q)
