"""HTTP Server for Riverside College FAQ Assistant Web Interface."""

import json
import mimetypes
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from app.config import BASE_DIR, EMBEDDING_MODEL, GROQ_MODEL
from app.ingest import ingest_faqs, load_vector_store
from app.rag import ask, build_rag_chain, build_retriever

STATIC_DIR = BASE_DIR / "static"


class FAQServerState:
    def __init__(self):
        self.rag_chain = None
        self.retriever = None
        self.initialized = False
        self.init_error = None

    def initialize(self):
        try:
            from scripts.generate_1200_faqs import build_1200_faqs
            build_1200_faqs()
        except Exception as e:
            print(f"FAQ builder initialization note: {e}")

        try:
            vector_store = load_vector_store()
            self.retriever = build_retriever(vector_store)
            self.rag_chain = build_rag_chain(self.retriever)
            self.initialized = True
            self.init_error = None
        except Exception as e:
            self.initialized = False
            self.init_error = str(e)


STATE = FAQServerState()


class FAQRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Clean logging output
        print(f"[{self.log_date_time_string()}] {format % args}")

    def _send_json(self, data: dict, status: int = HTTPStatus.OK):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _send_error(self, message: str, status: int = HTTPStatus.BAD_REQUEST):
        self._send_json({"error": message}, status=status)

    def do_OPTIONS(self):
        self.send_response(HTTPStatus.NO_CONTENT)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        path = self.path.split("?")[0]

        if path == "/api/status":
            self._send_json(
                {
                    "initialized": STATE.initialized,
                    "model": GROQ_MODEL,
                    "embedding": EMBEDDING_MODEL,
                    "error": STATE.init_error,
                }
            )
            return

        # Serve static files
        if path == "/":
            file_path = STATIC_DIR / "index.html"
        else:
            relative_path = path.lstrip("/")
            file_path = STATIC_DIR / relative_path

        # Resolve path safely to prevent directory traversal
        try:
            resolved_path = file_path.resolve()
            if not str(resolved_path).startswith(str(STATIC_DIR.resolve())):
                self.send_error(HTTPStatus.FORBIDDEN, "Access denied")
                return
        except Exception:
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return

        if resolved_path.is_file():
            mime_type, _ = mimetypes.guess_type(str(resolved_path))
            mime_type = mime_type or "application/octet-stream"
            content = resolved_path.read_bytes()

            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", mime_type)
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")

    def do_POST(self):
        if self.path == "/api/chat":
            content_length = int(self.headers.get("Content-Length", 0))
            body_data = self.rfile.read(content_length)
            try:
                payload = json.loads(body_data.decode("utf-8"))
            except Exception:
                self._send_error("Invalid JSON payload.")
                return

            question = payload.get("question", "").strip()
            if not question:
                self._send_error("Question cannot be empty.")
                return

            if not STATE.initialized:
                STATE.initialize()
                if not STATE.initialized:
                    self._send_error(
                        f"Failed to initialize RAG system: {STATE.init_error}",
                        status=HTTPStatus.INTERNAL_SERVER_ERROR,
                    )
                    return

            try:
                result = ask(question, STATE.rag_chain, STATE.retriever)
                formatted_sources = [
                    {
                        "source": doc.metadata.get("source", "college_faq.md"),
                        "content": doc.page_content,
                    }
                    for doc in result.get("sources", [])
                ]
                self._send_json(
                    {
                        "answer": result.get("answer", ""),
                        "sources": formatted_sources,
                    }
                )
            except Exception as e:
                self._send_error(f"Error generating answer: {str(e)}", status=500)
            return

        if self.path == "/api/ingest":
            try:
                ingest_faqs(reset=True)
                STATE.initialize()
                self._send_json(
                    {
                        "status": "success",
                        "message": "FAQ documents successfully ingested and indexed into ChromaDB.",
                    }
                )
            except Exception as e:
                self._send_error(f"Ingestion failed: {str(e)}", status=500)
            return

        self._send_error("Endpoint not found", status=HTTPStatus.NOT_FOUND)


def run_server(port: int = 8000):
    print("Initializing FAQ Assistant Web Engine...")
    STATE.initialize()
    if STATE.initialized:
        print("✓ Vector store and RAG pipeline loaded successfully.")
    else:
        print(f"⚠️ Initial setup notice: {STATE.init_error}")
        print("   (You can run 'Ingest Data' in the web interface to initialize ChromaDB)")

    server_address = ("", port)
    httpd = HTTPServer(server_address, FAQRequestHandler)
    print(f"\n✨ Web App Server running at: http://localhost:{port}")
    print("Press Ctrl+C to stop the server.\n")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down web server... Goodbye!")
        httpd.server_close()
