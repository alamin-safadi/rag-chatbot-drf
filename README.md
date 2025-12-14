# RAG Chatbot Backend (Django REST Framework)

This project is a Retrieval-Augmented Generation (RAG) chatbot backend built using Django REST Framework.

## Features
- Document-based Question Answering
- HuggingFace open-source LLM (FLAN-T5)
- ChromaDB vector database
- SentenceTransformer embeddings
- REST API based architecture

## Tech Stack
- Django REST Framework
- HuggingFace Transformers
- ChromaDB
- Sentence Transformers
- Python 3.12

## API Endpoint
POST /api/chat/

### Request Body
```json
{
  "question": "What is RAG?"
}
