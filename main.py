from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.upload_routes import router as upload_router
from app.routes.chat_routes import router as chat_router
from app.routes.document_routes import router as document_router

app = FastAPI(title="Company Document Chatbot API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router, prefix="/api", tags=["Upload"])
app.include_router(chat_router, prefix="/api", tags=["Chat"])
app.include_router(document_router, prefix="/api", tags=["Documents"])


@app.get("/")
def home():
    return {"message": "Company RAG Chatbot API is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
