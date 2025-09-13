import os
import pickle
import numpy as np
from openai import AzureOpenAI
import dotenv

# Load environment variables
dotenv.load_dotenv()

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("ENDPOINT"),
    api_key=os.getenv("API_KEY")
)
deployment = os.getenv("MODEL")

def euclidean_distance(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.linalg.norm(a - b)

def embed_text(text):
    response = client.embeddings.create(input=[text], model=deployment)
    return response.data[0].embedding

def search(query, vector_space_path="vector_space.pkl", top_k=3):
    with open(vector_space_path, 'rb') as f:
        data = pickle.load(f)

    chunks = data["chunks"]  # just raw strings, not (filename, text)
    embeddings = data["embeddings"]

    print(f"Loaded {len(chunks)} chunks.")

    query_embedding = embed_text(query)
    distances = [euclidean_distance(query_embedding, emb) for emb in embeddings]
    top_indices = np.argsort(distances)[:top_k]  # lower = better

    print(f"\nTop {top_k} results (by Euclidean distance):\n")
    for i, idx in enumerate(top_indices):
        text = chunks[idx]
        print(f"Result {i+1} - Distance: {distances[idx]:.4f}")
        print(text[:300])
        print("---\n")

if __name__ == "__main__":
    query = input("Enter your search query: ")
    search(query)
