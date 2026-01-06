# Quickstart: Chatbot RAG Integration for Docusaurus Book

## Prerequisites

- Node.js 18+ for frontend development
- Python 3.9+ for backend development
- Docker for containerization
- Access to Qdrant Cloud account
- Access to Neon Serverless Postgres account
- OpenAI API key (or alternative LLM provider)

## Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create environment file:
```bash
cp .env.example .env.local
```

4. Update environment variables in `.env.local`:
```
REACT_APP_API_URL=https://your-backend-url.hf.space/api
```

5. Start the development server:
```bash
npm run dev
```

## Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create environment file:
```bash
cp .env.example .env
```

5. Update environment variables in `.env`:
```
QDRANT_URL=your_qdrant_cloud_url
QDRANT_API_KEY=your_qdrant_api_key
NEON_DATABASE_URL=your_neon_database_url
OPENAI_API_KEY=your_openai_api_key
```

6. Start the backend server:
```bash
uvicorn main:app --reload
```

## Docker Setup for Hugging Face

1. Build the Docker image:
```bash
docker build -t chatbot-backend .
```

2. Run the container locally for testing:
```bash
docker run -p 8000:8000 --env-file .env chatbot-backend
```

## Environment Variables

### Frontend
- `REACT_APP_API_URL` - URL of the backend API

### Backend
- `QDRANT_URL` - URL for Qdrant Cloud instance
- `QDRANT_API_KEY` - API key for Qdrant Cloud
- `DATABASE_URL` - Connection string for Neon Serverless Postgres
- `OPENAI_API_KEY` - API key for OpenAI (or alternative)
- `HF_TOKEN` - Hugging Face token (if needed for deployment)

## API Endpoints

- `POST /api/chat` - Send a message to the chatbot
- `GET /api/health` - Check backend health status
- `GET /api/chat/history/{session_id}` - Get chat history for a session

## Testing

1. Frontend tests:
```bash
npm run test
```

2. Backend tests:
```bash
pytest
```

## Deployment

### Frontend to Vercel
```bash
vercel --prod
```

### Backend to Hugging Face
1. Push Docker image to Hugging Face Spaces
2. Configure environment variables in the Hugging Face Space settings
3. Ensure all API keys are properly set

## Troubleshooting

- If Qdrant connection fails, verify URL and API key
- If database connection fails, check Neon connection string
- If chat responses are slow, check API key quotas and network connectivity