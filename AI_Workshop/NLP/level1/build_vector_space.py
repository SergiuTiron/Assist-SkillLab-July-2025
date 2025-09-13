import os
import pickle
from openai import AzureOpenAI
import dotenv
from pdf_chunker import split_by_headings_and_chunk

import numpy as np

# Load credentials
dotenv.load_dotenv()
client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=os.getenv("ENDPOINT"),
    api_key=os.getenv("API_KEY")
)
deployment = os.getenv("MODEL")

def embed_texts(texts):
    response = client.embeddings.create(input=texts, model=deployment)
    return [item.embedding for item in response.data]

def build_vector_space(folder, out_path="vector_space.pkl", max_words=200):
    all_chunks = []
    for filename in os.listdir(folder):
        if filename.lower().endswith(".pdf"):
            print(f"Processing: {filename}")
            path = os.path.join(folder, filename)
            chunks = split_by_headings_and_chunk(path, max_words)
            all_chunks.extend(chunks)

    print(f"Embedding {len(all_chunks)} chunks...")
    embeddings = embed_texts(all_chunks)

    with open(out_path, 'wb') as f:
        pickle.dump({'chunks': all_chunks, 'embeddings': embeddings}, f)
    print(f"Saved vector space to {out_path}")

if __name__ == "__main__":
    build_vector_space("pdfs_to_process")
