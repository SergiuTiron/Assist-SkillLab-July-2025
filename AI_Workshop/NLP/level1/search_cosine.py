import pickle
import numpy as np
from openai import AzureOpenAI
import os
import dotenv

# Load credentials
dotenv.load_dotenv()
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("ENDPOINT"),
    api_key=os.getenv("API_KEY")
)
deployment = os.getenv("MODEL")

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def embed_text(text):
    response = client.embeddings.create(input=[text], model=deployment)
    return response.data[0].embedding

def search(query, vector_space_path="vector_space.pkl", top_k=3):
    with open(vector_space_path, 'rb') as f:
        data = pickle.load(f)

    chunks = data["chunks"]
    embeddings = data["embeddings"]

    print(f"Loaded {len(chunks)} chunks.")

    query_embedding = embed_text(query)
    similarities = [cosine_similarity(query_embedding, emb) for emb in embeddings]

    top_indices = np.argsort(similarities)[-top_k:][::-1]

    print(f"\nTop {top_k} results:\n")
    for i, idx in enumerate(top_indices):
        print(f"Result {i+1} - Score: {similarities[idx]:.4f}")
        print(chunks[idx][:300])
        print("---\n")

if __name__ == "__main__":
    query = input("Enter your search query: ")
    search(query)
