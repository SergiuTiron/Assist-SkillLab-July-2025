import os
import fitz  # PyMuPDF

import re

def split_by_headings_and_chunk(pdf_path, max_words=200):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    # Regex for headings: all caps, or numbered, or underlined
    heading_pattern = re.compile(r"^(\d+\.|[A-Z][A-Z\s\d:.-]+|[IVXLC]+\.|[A-Z][a-z]+\s?\d*\.?)+$", re.MULTILINE)
    # Split by headings
    splits = [m.start() for m in heading_pattern.finditer(text)]
    splits.append(len(text))
    chunks = []
    for i in range(len(splits)-1):
        section = text[splits[i]:splits[i+1]].strip()
        # Split section into 200-word chunks
        words = section.split()
        for j in range(0, len(words), max_words):
            chunk = ' '.join(words[j:j+max_words])
            if chunk:
                chunks.append(chunk)
    return chunks

def process_pdf_folder(folder_path, max_words=200):
    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.pdf')]
    for pdf_file in pdf_files:
        pdf_path = os.path.join(folder_path, pdf_file)
        print(f"Processing {pdf_file}...")
        chunks = split_by_headings_and_chunk(pdf_path, max_words=max_words)
        print(f"Extracted {len(chunks)} chunks from {pdf_file}.")
        for i, chunk in enumerate(chunks[:3]):
            print(f"Chunk {i}: {chunk[:100]}...")
        print()

if __name__ == "__main__":
    folder = "pdfs"  # Change to your folder name
    process_pdf_folder(folder, max_words=200)
