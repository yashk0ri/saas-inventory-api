from fastapi  import FastAPI
import app.db.models  # noqa: F401

from app.api.v1.router import router as v1_router

app = FastAPI(title="SaaS Application API", version="1.0.0" , description="API for managing users, subscriptions, and billing in a SaaS application.")

app.include_router(v1_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}