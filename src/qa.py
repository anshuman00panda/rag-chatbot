# retrieval + LLM (RAG) example
# src/qa.py
import os
from dotenv import load_dotenv
load_dotenv()

from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA

PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")

def make_qa():
    embeddings = OpenAIEmbeddings()
    vectordb = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings)
    retriever = vectordb.as_retriever(search_kwargs={"k": 3})

    # Chat model - adjust model name & temperature as desired
    llm = ChatOpenAI(temperature=0, model="gpt-4")
    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    return qa

if __name__ == "__main__":
    qa = make_qa()
    while True:
        q = input("\nQuestion (or 'exit'): ")
        if q.strip().lower() in ("exit", "quit"):
            break
        print("\n--- Answer ---")
        print(qa.run(q))
