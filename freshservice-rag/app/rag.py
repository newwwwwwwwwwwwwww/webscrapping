import google.generativeai as genai
from .config import GOOGLE_API_KEY
from .vectorstore import build_or_load_vectorstore

genai.configure(api_key="")

llm = genai.GenerativeModel("models/gemini-flash-latest")

_vectorstore = None
_retriever = None


def get_retriever():
    global _vectorstore, _retriever

    if _retriever is None:
        _vectorstore = build_or_load_vectorstore()
        _retriever = _vectorstore.as_retriever(search_kwargs={"k": 3})

    return _retriever


def answer_query(query: str):
    retriever = get_retriever()
    docs = retriever.invoke(query)

    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
You are a Freshservice API expert.

Use the documentation below as the source of truth.

Documentation:
{context}

Question:
{query}

Provide a curl command and explain parameters.
"""

    response = llm.generate_content(prompt)

    return {
        "answer": response.text,
        "sources": [d.page_content[:500] for d in docs]
    }
