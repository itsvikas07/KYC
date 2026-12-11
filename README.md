
# KYC – Know Your College

An AI-powered Retrieval-Augmented Generation (RAG) assistant designed to answer college-specific queries using institutional documents, academic regulations and course information.

KYC combines semantic search, keyword-based retrieval and Large Language Models (LLMs) to generate accurate, context-grounded responses with source references.

## Features

- AI-powered conversational question answering
- PDF document extraction and text preprocessing
- Automated document chunking and embedding generation
- Semantic vector search using pgvector
- Keyword-based retrieval using BM25
- Hybrid retrieval using Reciprocal Rank Fusion (RRF)
- Cross-Encoder reranking for improved retrieval relevance
- Neighboring chunk retrieval for enhanced context
- Source-grounded answer generation
- Document and page-level citations
- Fallback mechanism to minimize hallucinations
- Interactive React-based chat interface

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, Vite, CSS |
| Backend | FastAPI, Python |
| Database | PostgreSQL, Supabase |
| Vector Database | pgvector |
| Embedding Model | Sentence Transformers |
| Keyword Search | BM25 |
| Hybrid Retrieval | Reciprocal Rank Fusion |
| Reranking | Cross-Encoder |
| Answer Generation | Large Language Models |
| API Communication | Axios, REST APIs |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[College PDF Documents] --> B[PDF Extraction]
    B --> C[Text Chunking]
    C --> D[Embedding Generation]
    D --> E[(PostgreSQL + pgvector)]
    C --> F[BM25 Keyword Index]

    G[User Question] --> H[React Frontend]
    H --> I[FastAPI Backend]
    I --> J[Semantic Search]
    I --> K[Keyword Search]

    E --> J
    F --> K

    J --> L[Reciprocal Rank Fusion]
    K --> L
    L --> M[Cross-Encoder Reranking]
    M --> N[Context Construction]
    N --> O[LLM Answer Generation]
    O --> P[Answer with Source Citations]
    P --> H
```

## How It Works

### 1. Document Ingestion

College documents are processed through a document ingestion pipeline:

- Extract text from PDF documents.
- Split extracted text into smaller chunks.
- Generate vector embeddings using Sentence Transformers.
- Store embeddings and document metadata in PostgreSQL using pgvector.

### 2. Hybrid Retrieval

When a user submits a question, the system performs two types of retrieval:

- Semantic Search: Retrieves chunks based on contextual similarity.
- BM25 Search: Retrieves chunks based on keyword relevance.

The results are combined using Reciprocal Rank Fusion (RRF).

### 3. Reranking

A Cross-Encoder model evaluates the relevance of retrieved chunks against the user question to improve the quality of the selected context.

### 4. Context Construction

Relevant document chunks are combined to construct the context provided to the Large Language Model.

Neighboring chunks can be retrieved to preserve information that spans multiple chunks.

### 5. Answer Generation

The LLM generates an answer using the retrieved document context.

If sufficient information is unavailable, the system returns:

> Information not found in the college documents.

This approach helps reduce hallucinations and improve response reliability.

## Project Structure

```text
KYC/
├── backend/
│   ├── main.py
│   ├── db.py
│   ├── pdf_service.py
│   ├── chunk_service.py
│   ├── embedding_service.py
│   ├── vector_service.py
│   ├── keyword_service.py
│   ├── hybrid_service.py
│   ├── rerank_service.py
│   ├── rag_service.py
│   ├── llm_service.py
│   ├── citation_service.py
│   ├── index_documents.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Sidebar.jsx
│   │   │   ├── ChatInput.jsx
│   │   │   ├── ChatMessage.jsx
│   │   │   ├── SourceCard.jsx
│   │   │   └── WelcomeScreen.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.css
│   └── package.json
│
├── documents/
├── evaluation/
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL or Supabase account
- pgvector extension
- LLM API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/itsvikas07/KYC.git
cd KYC
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Environment Variables

Create a `.env` file inside the backend directory.

Configure the database connection URL, LLM API credentials and model settings required by the backend.

Ensure that the pgvector extension is enabled in your PostgreSQL database and that the required database tables and search functions are configured.

Never commit the `.env` file to GitHub.

### 4. Document Indexing

Place the required college documents inside the `documents` directory.

Configure the document paths in the indexing script and run:

```bash
python index_documents.py
```

### 5. Start the Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

Swagger API documentation:

```text
http://localhost:8000/docs
```

### 6. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside the frontend directory:

```env
VITE_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

Open the application at:

```text
http://localhost:5173
```

## Example Queries

- What is the syllabus for 23N504?
- Which textbooks should I refer to for 23N604?
- What are the topics covered in Computer Networks?
- What are the academic regulations of the college?
- What are the reference books for Natural Language Processing?

## Key Engineering Concepts

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Natural Language Processing (NLP)
- Information Retrieval
- Vector Embeddings
- Semantic Similarity
- Hybrid Search
- Reciprocal Rank Fusion
- Cross-Encoder Reranking
- Context Engineering
- Prompt Engineering
- Hallucination Mitigation
- REST API Development
- Full-Stack Application Development

## Future Enhancements

- Retrieval and response latency optimization
- Automated RAG evaluation pipeline
- Retrieval precision and recall measurement
- Answer faithfulness and relevance evaluation
- Response caching
- Streaming responses
- Conversational memory
- Support for additional document formats
- User authentication and chat history
- Cloud deployment

## Project Status

Under active development.

The core RAG pipeline and frontend integration have been implemented. Further work focuses on retrieval optimization, evaluation, response reliability and deployment.

## Author

**Vikas Muppudathi**

B.E. Computer Science and Engineering  
Artificial Intelligence and Machine Learning  
PSG College of Technology, Coimbatore

- GitHub: [itsvikas07](https://github.com/itsvikas07)
- LinkedIn: [Vikas Muppudathi](https://www.linkedin.com/in/vikas-muppudathi-5a7a72350/)

## Disclaimer

KYC is an independent academic project and is not an official college information system. Responses are based on the documents available to the application.
