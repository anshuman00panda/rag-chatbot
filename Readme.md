# RAG Chatbot Project

This is a Retrieval-Augmented Generation (RAG) chatbot built with:

- **LangChain** for orchestration
- **ChromaDB** for local vector storage
- **OpenAI API** for embeddings and LLM
- **FastAPI** for serving the chatbot as an API

## Getting Started

1. Clone the repo:
   ```bash
   git clone https://github.com/anshuman00panda/rag-chatbot.git
   cd rag-chatbot
   ```

2. Create and activate a Python virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up your `.env` file with required API keys (see `.env.example` if available).

5. Ingest your data:
   ```bash
   python src/ingest.py
   ```

6. Start the FastAPI server:
   ```bash
   uvicorn src.app:app --reload
   ```

7. Access the API at [http://localhost:8000/docs](http://localhost:8000/docs) for Swagger UI.

## How to Run

1. Ensure you have completed the "Getting Started" steps.

2. To run the FastAPI server locally, use the following command:
   ```bash
   uvicorn src.app:app --reload
   ```

3. The API will be available at [http://localhost:8000](http://localhost:8000).

4. You can interact with the chatbot using the `/chat` endpoint.  
   For example, send a POST request to `http://localhost:8000/chat` with a JSON body:
   ```json
   {
     "q": "Your question here"
   }
   ```

5. You can also use the interactive Swagger UI at [http://localhost:8000/docs](http://localhost:8000/docs).

6. To stop the server, interrupt the process in the terminal (e.g., `Ctrl+C`).
