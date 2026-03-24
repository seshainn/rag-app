from fastapi import APIRouter, UploadFile, HTTPException
from fastapi.responses import StreamingResponse
from app.rag.loader import load_text
from app.rag.chunking import semantic_chunk
from app.rag.embeddings import get_embedding
from app.rag.vector_store import VectorStore
from app.rag.retrieval import retrieve
from app.rag.generator import generate_stream
from app.utils.logger import logger

router = APIRouter()

vector_store = VectorStore()

# Upload route
@router.post("/upload")
async def upload(file: UploadFile):
    try:
        text = load_text(file)
        chunks = semantic_chunk(text)
        embeddings = [get_embedding(c) for c in chunks]
        vector_store.add(embeddings, chunks)

        return {"message": "Indexed successfully", "chunks": len(chunks)}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/query")
def query(q: str):
    chunks = retrieve(q, vector_store) # call retrieve function in app/rag/retrieval.py to retrieve chunks which are similar to query

    # Logging
    logger.info(f"Query: {q}")
    logger.info(f"Retrieved: {chunks}")

    return {"chunks": chunks}


@router.get("/stream")
def stream(q: str):
    chunks = retrieve(q, vector_store)

    def generator():
        yield from generate_stream(q, chunks) # call generate_stream function in app/rag/generator.py

    return StreamingResponse(generator(), media_type="text/plain")