# 🤖 RAG Chatbot App

A Retrieval-Augmented Generation (RAG) based chatbot that allows users to upload documents and ask questions grounded in those documents.

---

## 🚀 Features

* 📄 Upload documents and index them
* 🔍 Semantic search using embeddings
* 🤖 LLM-powered answer generation
* ⚡ Streaming responses
* 🎯 Context-aware answers using retrieved chunks
* 🎨 Clean Gradio UI

---

## 🧠 How It Works

1. **Document Ingestion**

   * Uploaded documents are split into chunks
   * Each chunk is converted into embeddings
   * Embeddings are stored in a vector database

2. **Query Processing**

   * User question is converted into an embedding
   * Vector DB performs similarity search
   * Top-k relevant chunks are retrieved

3. **Answer Generation**

   * Retrieved chunks are passed as context
   * LLM generates an answer based on context
   * Response is streamed to the UI

---

## 🏗️ Tech Stack

* **Frontend**: Gradio
* **Backend**: FastAPI
* **LLM**: Gemini (gemini-3-flash-preview)
* **Embeddings**: Gemini Embeddings
* **Vector Database**: ChromaDB
* **Dependency and Packaging**: Poetry

---

## 📂 Project Structure

```
.
├── app/
│   ├── rag/
│   │   ├── generator.py      # LLM streaming logic
│   │   ├── retriever.py      # Vector DB search
│   │   └── ingest.py         # Document ingestion
|   |   |__ vector_store.py   # Vector DB class
|   |   |__ chunking.py       # chunking logic
|   |
│   ├── main.py               # FastAPI routes
│
├── UI/
│   └── gradio_app.py         # Gradio frontend
│
├── .env
├── pyproject.toml
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <repo-url>
cd <repo-folder>
```

### 2. Install dependencies

```bash
poetry install 
```

### 3. Create virtual environment

```bash
poetry env activate
```

### 4. Configure environment variables

Create a `.env` file:

```env
API_URL=http://localhost:8000
GOOGLE_API_KEY=your_api_key
```

---

## ▶️ Running the Application

### Start Backend (FastAPI)

```bash
uvicorn app.main:app --reload
```

### Start Frontend (Gradio)

```bash
python UI/gradio_app.py
```

---

## 🧪 Example Usage

1. Upload a document
2. Ask a question like:

   ```
   What are the types of LLMs?
   ```
3. The app retrieves relevant chunks and generates an answer

---

## ⚠️ Limitations

* No chat history (stateless queries)
* Retrieval may return irrelevant chunks for ambiguous queries
* No reranking or similarity threshold
* Supports only single document upload
* No grounding validation for answers

---

## 🔮 Future Improvements

* Add chat history (conversational RAG)
* Implement reranking (BM25 + embeddings)
* Add similarity threshold filtering
* Multi-document support
* Source citation UI
* Better evaluation & grounding checks

---

## 🙌 Acknowledgements

* Gradio for UI
* ChromaDB for vector storage
* Google Gemini for LLM & embeddings

---

## 📌 Summary

This project demonstrates a basic RAG pipeline combining semantic search with LLMs to generate context-aware answers. It serves as a strong foundation for building production-grade AI assistants.
