from fastapi import FastAPI
from app.translate import router

app = FastAPI(title="Example FastAPI + Uvicorn App", version="0.1.0")

app.include_router(router, prefix="/v1/translate", tags=["translate"])


@app.get("/health", tags=["health"])
async def health():
    """
    Health check endpoint. Useful for load balancers and readiness/liveness probes.
    """
    return {"status": "ok"}
