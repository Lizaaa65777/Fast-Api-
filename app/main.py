from fastapi import FastAPI
from app.api.routes import recommend
from app.database import engine, Base
from app.core.config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)

app.include_router(recommend.router, prefix="/api/v1", tags=["recommendations"])

@app.get("/")
async def root():
    return {"message": "Welcome to the Movie Recommendation API"}
@app.get("/health")
async def health_check():
    return {"status": "ok", "model_loaded": model is not None}
