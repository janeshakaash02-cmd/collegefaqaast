from app.ingest import ingest_faqs

if __name__ == "__main__":
    print("Ingesting FAQs into ChromaDB...")
    ingest_faqs(reset=True)
    print("Done!")
