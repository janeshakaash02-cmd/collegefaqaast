"""Standalone ingestion script for poc-AI College FAQ Assistant.

Loads Markdown and TXT FAQ files from data/, splits them into text chunks,
and indexes them in ChromaDB vector database.
"""

from pathlib import Path
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
import shutil

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CHROMA_DIR = BASE_DIR / "chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def run_ingestion():
    print(f"1. Loading FAQ documents from: {DATA_DIR}")
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    documents = []
    for pattern in ("**/*.md", "**/*.txt"):
        loader = DirectoryLoader(
            str(DATA_DIR),
            glob=pattern,
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"},
            show_progress=False,
        )
        documents.extend(loader.load())

    print(f"   Loaded {len(documents)} document(s).")

    print("\n2. Splitting documents into text chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(documents)
    print(f"   Created {len(chunks)} text chunks.")

    print(f"\n3. Generating embeddings with '{EMBEDDING_MODEL}'...")
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    if CHROMA_DIR.exists():
        print(f"   Resetting existing vector store at: {CHROMA_DIR}")
        shutil.rmtree(CHROMA_DIR)

    print("\n4. Indexing chunks into ChromaDB...")
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
    )

    print(f"\n Success! Indexed {len(chunks)} chunks in ChromaDB at {CHROMA_DIR}")
    return vector_store


if __name__ == "__main__":
    run_ingestion()
