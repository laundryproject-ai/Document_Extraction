from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI(title="Intelligent Document Extraction API")
app.include_router(router)