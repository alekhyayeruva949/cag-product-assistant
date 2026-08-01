from fastapi import FastAPI

from app.cache.context_cache import context_cache
from app.api.chat import router as chat_router

app = FastAPI(
    title="CAG Product Assistant",
    version="1.0.0"
)

app.include_router(chat_router)

@app.on_event("startup")
def startup():
    context_cache.load_catalog()

@app.get("/")
def home():
    return {
        "message": "Context Cache Loaded Successfully"
    }

@app.get("/context")
def get_context():
    return {
        "context": context_cache.get_context()
    }