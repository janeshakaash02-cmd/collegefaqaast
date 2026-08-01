from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import (
    CHROMA_DIR,
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    DATA_DIR,
    EMBEDDING_MODEL,
)


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


def load_faq_documents() -> list[Document]:
    """Load all markdown and text FAQ files from the data directory."""
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    documents: list[Document] = []
    for pattern in ("**/*.md", "**/*.txt"):
        loader = DirectoryLoader(
            str(DATA_DIR),
            glob=pattern,
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"},
            show_progress=False,
            use_multithreading=False,
        )
        documents.extend(loader.load())

    if not documents:
        raise ValueError(f"No FAQ documents found in {DATA_DIR}")

    return documents


def split_documents(documents: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    return splitter.split_documents(documents)


def build_vector_store(chunks: list[Document], *, reset: bool = True) -> Chroma:
    embeddings = get_embeddings()

    if reset and CHROMA_DIR.exists():
        import shutil

        shutil.rmtree(CHROMA_DIR)

    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(CHROMA_DIR),
    )


def ingest_faqs(*, reset: bool = True) -> Chroma:
    try:
        from scripts.generate_1200_faqs import build_1200_faqs
        build_1200_faqs()
    except Exception as e:
        print(f"Warning: FAQ builder execution note: {e}")

    documents = load_faq_documents()
    chunks = split_documents(documents)
    vector_store = build_vector_store(chunks, reset=reset)
    print(f"Loaded {len(documents)} document(s) -> {len(chunks)} chunks -> indexed in {CHROMA_DIR}")
    return vector_store


def load_vector_store() -> Chroma:
    if not CHROMA_DIR.exists():
        raise FileNotFoundError(
            f"Vector store not found at {CHROMA_DIR}. Run: python main.py ingest"
        )

    return Chroma(
        persist_directory=str(CHROMA_DIR),
        embedding_function=get_embeddings(),
    )
