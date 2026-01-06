# Chatbot RAG Backend

This is the backend for the Chatbot RAG Integration for Docusaurus Book with Hugging Face Backend.

## Overview

The backend provides a FastAPI-based API that handles chatbot queries using Retrieval-Augmented Generation (RAG). It integrates with Qdrant for vector search, Neon Serverless Postgres for logging, and OpenAI for response generation.

## Tech Stack

- **Backend Framework**: FastAPI
- **Database**: Neon Serverless Postgres
- **Vector Database**: Qdrant
- **AI Service**: OpenAI
- **Containerization**: Docker
- **Deployment**: Hugging Face Spaces

## Setup

1. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp backend/.env.example backend/.env
   # Edit backend/.env with your actual values
   ```

3. Run the application:
   ```bash
   uvicorn backend.main:app --reload
   ```

## API Endpoints

- `POST /api/chat` - Send a message to the chatbot
- `GET /api/chat/history/{session_id}` - Get chat history for a session
- `GET /health` - Check backend health status

## Docker Deployment

To build and run with Docker:

```bash
# Build the image
docker build -f backend/docker/Dockerfile -t chatbot-backend .

# Run the container
docker run -p 7860:7860 --env-file backend/.env chatbot-backend
```

## Environment Variables

- `QDRANT_URL` - URL for Qdrant Cloud instance
- `QDRANT_API_KEY` - API key for Qdrant Cloud
- `DATABASE_URL` - Connection string for Neon Serverless Postgres
- `OPENAI_API_KEY` - API key for OpenAI
- `HF_TOKEN` - Hugging Face token (if needed for deployment)
- `DEBUG` - Enable debug mode (True/False)

## Architecture

The backend is organized into the following modules:

- `backend/api/` - API routes and endpoints
- `backend/db/` - Database models and interaction functions
- `backend/rag/` - RAG functionality and vector search
- `backend/models/` - Pydantic models for validation
- `backend/config.py` - Configuration management
- `backend/main.py` - Application entry point

## Deployment

The backend is designed to be deployed on Hugging Face Spaces using Docker. The Dockerfile in `backend/docker/` contains the necessary configuration for Hugging Face deployment.