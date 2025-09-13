# Module3 Project

This repository contains code for processing, chunking, embedding, and searching PDF and music data using various vector space and semantic search techniques.

## Structure
- `level1/`: PDF chunking, vector space building, and search scripts.
- `level2/`: Music data chunking, embedding, and search scripts.
- `pdfs/`, `pdfs_to_process/`: Folders for PDF files.
- `chroma_db/`, `data/`: Music data and embeddings.

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Place your PDF files in the appropriate folders.

## Usage
- Run scripts in `level1/` for PDF processing and search.
- Run scripts in `level2/` for music data processing and search.

## Notes
- Do not commit large data files, `.pkl`, `.sqlite3`, or `__pycache__` folders.
- Configure environment variables in `.env` files as needed.

