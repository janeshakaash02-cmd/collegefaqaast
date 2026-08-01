"""poc-AI College FAQ Assistant — LangChain RAG demo."""

import argparse
import sys

from app.ingest import ingest_faqs, load_vector_store
from app.rag import ask, build_rag_chain, build_retriever


def cmd_ingest(_: argparse.Namespace) -> None:
    ingest_faqs(reset=True)


def cmd_chat(_: argparse.Namespace) -> None:
    vector_store = load_vector_store()
    retriever = build_retriever(vector_store)
    rag_chain = build_rag_chain(retriever)

    print("\npoc-AI College FAQ Assistant")
    print("Ask about admissions, fees, hostel, exams, placements, and more.")
    print("Type 'quit' or 'exit' to leave.\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not question:
            continue
        if question.lower() in {"quit", "exit", "q"}:
            print("Goodbye!")
            break

        result = ask(question, rag_chain, retriever)
        print(f"\nAssistant: {result['answer']}\n")

        if result["sources"]:
            print("Sources:")
            for i, doc in enumerate(result["sources"], start=1):
                source = doc.metadata.get("source", "unknown")
                preview = doc.page_content[:100].replace("\n", " ")
                print(f"  [{i}] {source}: {preview}...")
            print()


def cmd_ask(args: argparse.Namespace) -> None:
    vector_store = load_vector_store()
    retriever = build_retriever(vector_store)
    rag_chain = build_rag_chain(retriever)
    result = ask(args.question, rag_chain, retriever)
    print(result["answer"])


def cmd_web(args: argparse.Namespace) -> None:
    from app.server import run_server
    run_server(port=args.port)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="poc-AI College FAQ Assistant (LangChain RAG)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    ingest_parser = subparsers.add_parser("ingest", help="Load FAQs and build the vector index")
    ingest_parser.set_defaults(func=cmd_ingest)

    chat_parser = subparsers.add_parser("chat", help="Interactive FAQ chat")
    chat_parser.set_defaults(func=cmd_chat)

    ask_parser = subparsers.add_parser("ask", help="Ask a single question")
    ask_parser.add_argument("question", help="Question to ask the assistant")
    ask_parser.set_defaults(func=cmd_ask)

    web_parser = subparsers.add_parser("web", help="Launch interactive Web UI")
    web_parser.add_argument("--port", type=int, default=8000, help="Port to run the web server on (default: 8000)")
    web_parser.set_defaults(func=cmd_web)

    args = parser.parse_args()
    try:
        args.func(args)
    except (ValueError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
