# ingest + embed -> Chroma
# src/ingest.py
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")

# LangChain imports
from langchain.document_loaders import TextLoader, PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma

def load_file(path: Path):
    if path.suffix.lower() == ".pdf":
        loader = PyPDFLoader(str(path))
        return loader.load()
    else:
        # fallback to plain text loader
        loader = TextLoader(str(path))
        return loader.load()

def ingest(data_dir="data", persist_dir=PERSIST_DIR):
    data_dir = Path(data_dir)
    docs = []
    for p in data_dir.glob("*"):
        docs.extend(load_file(p))

    # chunk documents
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = []
    for d in docs:
        chunks.extend(splitter.split_documents([d]))

    # embeddings and Chroma
    embeddings = OpenAIEmbeddings()
    vectordb = Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory=persist_dir)
    vectordb.persist()
    print(f"Ingested {len(chunks)} chunks into {persist_dir}")

if __name__ == "__main__":
    ingest()
