from fastapi import APIRouter, UploadFile

router = APIRouter()

@router.post("/upload")
async def upload(file: UploadFile):
    return {}

@router.get("/stream")
def stream(q: str):
    return