from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq

from app.config import GROQ_API_KEY, GROQ_MODEL, RETRIEVAL_K


SYSTEM_PROMPT = """You are the official FAQ Assistant for Riverside Educational Campus.
Answer student, parent, and visitor questions directly using the provided context from official college FAQs.
Be helpful, friendly, clear, and informative. Ensure common questions about campus size, canteens, hostels, courses, admissions, fees, and facilities are answered directly using the context.
If the provided context truly does not mention the topic, politely inform the user and suggest contacting admissions@riversidecollege.edu.in or +91-80-1234-5678.

Context:
{context}"""


def format_docs(docs) -> str:
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def build_retriever(vector_store: Chroma):
    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": RETRIEVAL_K},
    )


def build_rag_chain(retriever):
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is not set. Copy .env.example to .env and add your Groq API key."
        )

    llm = ChatGroq(
        model=GROQ_MODEL,
        groq_api_key=GROQ_API_KEY,
        temperature=0,
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            ("human", "{question}"),
        ]
    )

    return (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )


def ask(question: str, rag_chain, retriever) -> dict:
    answer = rag_chain.invoke(question)
    sources = retriever.invoke(question)
    return {"answer": answer, "sources": sources}
