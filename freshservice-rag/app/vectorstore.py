import json
import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from .config import TEXT_FILE, FAISS_DIR



def build_or_load_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    index_file = os.path.join(FAISS_DIR, "index.faiss")

    # ✅ Load only if FAISS index REALLY exists
    if os.path.exists(index_file):
        return FAISS.load_local(
            FAISS_DIR,
            embeddings,
            allow_dangerous_deserialization=True
        )

    # 🔨 Otherwise build from scratch
    if not os.path.exists(TEXT_FILE):
        raise RuntimeError(
            "ticket_attributes_text.json not found. Scraper must run first."
        )

    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        text = json.load(f)["content"]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    documents = splitter.create_documents([text])

    vectorstore = FAISS.from_documents(documents, embeddings)

    os.makedirs(FAISS_DIR, exist_ok=True)
    vectorstore.save_local(FAISS_DIR)

    return vectorstore
