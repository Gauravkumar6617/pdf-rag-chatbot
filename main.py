from fastapi import FastAPI
from router.rag import router as rag_router

app = FastAPI()

app.include_router(rag_router)

@app.get("/health")
def health_check():
    return {"status": "ok"} 