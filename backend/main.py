from fastapi import FastAPI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Chatbot RAG API",
    description="API for the chatbot with RAG functionality integrated with Docusaurus book",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Chatbot RAG API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": "2026-01-06"}

# Include API routes
from backend.api import chat
app.include_router(chat.router, prefix="/api", tags=["chat"])