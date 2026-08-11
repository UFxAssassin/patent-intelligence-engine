from fastapi import FastAPI

app = FastAPI(
    title="Patent Intelligence Engine",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the health status of the API."""
    return {"status": "healthy"}