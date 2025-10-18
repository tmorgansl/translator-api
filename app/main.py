from fastapi import FastAPI

app = FastAPI(title="Example FastAPI + Uvicorn App", version="0.1.0")


@app.get("/health", tags=["health"])
async def health():
    """
    Health check endpoint. Useful for load balancers and readiness/liveness probes.
    """
    return {"status": "ok"}
