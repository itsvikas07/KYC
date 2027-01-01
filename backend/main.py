from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from llm_service import generate_answer
from fastapi import UploadFile, File
from pdf_service import extract_text
from chunk_service import process_pages
from vector_service import semantic_search, store_chunks
from pathlib import Path
from uuid import uuid4
from rag_service import rag_answer
import json
from hybrid_service import hybrid_search
from keyword_service import keyword_search
from rerank_service import rerank_search
from fastapi.middleware.cors import CORSMiddleware
from advanced_service import advanced_search
from keyword_service import invalidate_bm25_cache
app = FastAPI(title="KYC")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)
class Question(BaseModel):
    question: str = Field(min_length=1)

@app.get("/")
def home():
    return {"message": "Welcome to KYC"}

@app.post("/ask")
def ask(data: Question):
    try:
        answer = generate_answer(data.question)

        return {
            "question": data.question,
            "answer": answer
        }

    except Exception as e:
        print("Actual error:", e)

        raise HTTPException(
            status_code=502,
            detail="Unable to generate AI response"
        )
class ContextQuestion(BaseModel):
    context: str
    question: str

@app.post("/ask-with-context")
def ask_with_context(data: ContextQuestion):

    prompt = f"""
    Answer the question using only the given context.

    If the answer is not available in the context,
    say "Information not found in the documents."

    Context:
    {data.context}

    Question:
    {data.question}
    """

    try:
        answer = generate_answer(prompt)

        return {"answer": answer}

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to generate AI response"
        )
BASE_DIR = Path(__file__).resolve().parent

UPLOAD_DIR = BASE_DIR / "uploads"
PROCESSED_DIR = BASE_DIR / "processed"

UPLOAD_DIR.mkdir(exist_ok=True)
PROCESSED_DIR.mkdir(exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024


@app.post("/upload")
def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    document_id = str(uuid4())

    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    json_path = PROCESSED_DIR / f"{document_id}.json"

    try:
        content = file.file.read(MAX_FILE_SIZE + 1)

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size exceeds 10 MB"
            )

        with open(file_path, "wb") as buffer:
            buffer.write(content)

        pages = extract_text(file_path)

        chunks = process_pages(pages, file.filename)

        if not chunks:
            raise HTTPException(
                status_code=422,
                detail="No extractable text found in PDF"
            )

        for chunk in chunks:
            chunk["document_id"] = document_id

        with open(json_path, "w", encoding="utf-8") as output:
            json.dump(chunks, output, indent=4, ensure_ascii=False)
        indexed_count = store_chunks(chunks)
        invalidate_bm25_cache()
        return {
        "message": "Document processed successfully",
        "document_id": document_id,
        "document_name": file.filename,
        "total_pages": len(pages),
        "total_chunks": len(chunks),
        "indexed_chunks": indexed_count,
        "sample_chunks": chunks[:3]
        }

    except HTTPException:
        file_path.unlink(missing_ok=True)
        json_path.unlink(missing_ok=True)
        raise

    except Exception as e:
        file_path.unlink(missing_ok=True)
        json_path.unlink(missing_ok=True)

        print("PDF processing error:", e)

        raise HTTPException(
            status_code=422,
            detail="Unable to process PDF document"
        )

    finally:
        file.file.close()
class SearchRequest(BaseModel):

    question: str = Field(min_length=1)

    top_k: int = Field(
        default=5,
        ge=1,
        le=20
    )


@app.post("/search")
def search_documents(data: SearchRequest):

    try:

        results = semantic_search(
            data.question,
            data.top_k
        )

        return {
            "question": data.question,
            "total_results": len(results),
            "results": results
        }

    except Exception as e:

        print("Search error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to search documents"
        )

@app.post("/search/keyword")
def search_keyword(data: SearchRequest):

    try:

        results = keyword_search(
            data.question,
            data.top_k
        )

        return {
            "question": data.question,
            "total_results": len(results),
            "results": results
        }

    except Exception as e:

        print("Keyword search error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to perform keyword search"
        )

@app.post("/search/rerank")
def search_rerank(data: SearchRequest):

    try:

        results = rerank_search(
            data.question,
            data.top_k
        )

        return {
            "question": data.question,
            "total_results": len(results),
            "results": results
        }

    except Exception as e:

        print("Reranking error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to perform reranking"
        )


class RAGRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=10
    )


@app.post("/rag/ask")
def ask_rag(data: RAGRequest):

    try:

        question = data.question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        result = rag_answer(
            question,
            data.top_k
        )

        return result

    except HTTPException:
        raise

    except Exception as e:

        print("RAG error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to generate RAG answer"
        )

@app.post("/search/hybrid")
def search_hybrid(data: SearchRequest):

    try:

        results = hybrid_search(
            data.question,
            data.top_k
        )

        return {
            "question": data.question,
            "total_results": len(results),
            "results": results
        }

    except Exception as e:

        print("Hybrid search error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to perform hybrid search"
        )


@app.post("/search/advanced")
def search_advanced(data: SearchRequest):

    try:

        results = advanced_search(
            data.question,
            top_k=data.top_k
        )

        for result in results:

            result.pop("rerank_text", None)
            result.pop("neighbor_chunks", None)

        return {
            "question": data.question,
            "total_results": len(results),
            "results": results
        }

    except Exception as e:

        print("Advanced search error:", e)

        raise HTTPException(
            status_code=500,
            detail="Advanced search failed"
        )
