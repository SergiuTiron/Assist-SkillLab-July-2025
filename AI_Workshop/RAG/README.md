
# RAG Q&A Project

This project provides a simple Retrieval-Augmented Generation (RAG) question-answering system using local MiniLM embeddings and Azure GPT. It loads precomputed embeddings and allows you to ask questions, retrieving relevant context and generating answers using Azure OpenAI.

## Main Script

- `level1/search_rag.py` — Main entry point for RAG Q&A. Loads `rag_embeddings.pkl` and provides a CLI for asking questions.


## Data Files

- `level1/rag_embeddings.pkl` — Precomputed embeddings and text chunks for retrieval. (Not included in the repository. You must generate this file yourself.)

## How to Use

1. Generate `rag_embeddings.pkl` and place it in the `level1/` folder. (See instructions below.)
## Generating Embeddings

You need to generate the `rag_embeddings.pkl` file before running the RAG Q&A script. Use your own chunking and embedding pipeline to create this file, or adapt the script to your data. The file should be a pickle containing a dictionary with keys:

- `chunks`: a list of text chunks
- `embeddings`: a numpy array of shape (N, 384) with MiniLM embeddings

Example structure:
```python
{
	'chunks': [text_chunk1, text_chunk2, ...],
	'embeddings': numpy.ndarray (N, 384)
}
```
2. Set your Azure OpenAI credentials in a `.env` file (see below).
3. Run the script:
	```bash
	python level1/search_rag.py
	```
4. Enter your questions at the prompt.

## Requirements

- Python 3.11+
- numpy
- sentence-transformers
- azure-ai-inference
- python-dotenv

Install dependencies with:
```bash
pip install -r requirements.txt
```

## .env Example

```
AZURE_OPENAI_ENDPOINT=your-endpoint-url
AZURE_OPENAI_KEY=your-api-key
AZURE_OPENAI_MODEL_NAME=your-model-deployment
```

