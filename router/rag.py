from fastapi import APIRouter, HTTPException
from model.chat import UploadFile, ChatRequest
from service.pdf import load_and_splitPdf
from service.vector_Store import add_to_vector_store, search_chunks
from service.llm import get_rag_response

router = APIRouter(prefix="/rag", tags=["RAG"])


@router.post("/upload")
def upload_pdf(request: UploadFile):
    """
    Endpoint 1: Upload and index a PDF
    
    Flow:
    1. Load PDF from file_path
    2. Split into chunks
    3. Store chunks as embeddings in ChromaDB
    """
    try:
        # Step 1 & 2: Load PDF and split into chunks
        chunks = load_and_splitPdf(request.file_path)

        # Step 3: Embed and store in ChromaDB
        add_to_vector_store(chunks)

        return {
            "message": "PDF uploaded and indexed successfully",
            "chunks_stored": len(chunks)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ask")
def ask_question(request: ChatRequest):
    """
    Endpoint 2: Ask a question about the uploaded PDF
    
    Flow:
    1. Search ChromaDB for relevant chunks
    2. Send chunks + question to Grok
    3. Return the answer
    """
    try:
        # Step 1: Find the most relevant chunks for this question
        context = search_chunks(request.question_asked)

        # Step 2 & 3: Ask Grok with the context injected
        answer = get_rag_response(context, request.question_asked)

        return {
            "question": request.question_asked,
            "answer": answer,
            "context_used": context  # optional: shows what chunks were used
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))