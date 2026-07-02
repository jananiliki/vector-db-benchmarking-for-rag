from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["api"])


@router.get("/info")
def project_info():
    return {"name": "Vector DB Benchmarking for RAG", "version": "0.1.0"}
