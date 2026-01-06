# Data Model: Chatbot RAG Integration for Docusaurus Book

## Entities

### User Query
- **id**: UUID (Primary Key)
- **session_id**: UUID (Foreign Key to Chat Session)
- **query_text**: Text (The user's question)
- **query_embedding**: Vector (Embedding of the query for RAG)
- **timestamp**: DateTime (When the query was made)
- **selected_text**: Text (Optional text selected by user on the page)
- **page_context**: Text (Context of the page where query was made)

### Chat Interaction
- **id**: UUID (Primary Key)
- **user_query_id**: UUID (Foreign Key to User Query)
- **response_text**: Text (The chatbot's response)
- **response_metadata**: JSON (Token usage, confidence score, sources used)
- **timestamp**: DateTime (When the response was generated)
- **response_time_ms**: Integer (Time taken to generate response)

### Chat Session
- **id**: UUID (Primary Key)
- **user_id**: UUID (Optional, for logged-in users)
- **session_start**: DateTime (When session started)
- **session_end**: DateTime (When session ended, null if active)
- **page_context**: Text (Current page context for the session)

### Book Content Chunk
- **id**: UUID (Primary Key)
- **content**: Text (Chunk of book content)
- **embedding**: Vector (Embedding for similarity search)
- **page_reference**: Text (Reference to the source page/chapter)
- **metadata**: JSON (Additional metadata like section, chapter, etc.)
- **created_at**: DateTime

### User Interaction Log
- **id**: UUID (Primary Key)
- **user_query_id**: UUID (Foreign Key to User Query)
- **chat_interaction_id**: UUID (Foreign Key to Chat Interaction)
- **feedback_rating**: Integer (Optional: 1-5 star rating)
- **feedback_text**: Text (Optional: user feedback)
- **timestamp**: DateTime
- **ip_address**: Text (User's IP for analytics)
- **user_agent**: Text (Browser/device info)

## Relationships

- Chat Session (1) ←→ (Many) User Query
- User Query (1) ←→ (1) Chat Interaction
- User Query (1) ←→ (Many) Book Content Chunk (via similarity search)
- User Query (1) ←→ (1) User Interaction Log

## Validation Rules

- User Query: query_text must be 1-2000 characters
- Chat Interaction: response_text must be 1-10000 characters
- User Interaction Log: feedback_rating must be 1-5 if provided
- Book Content Chunk: embedding must be a valid vector representation

## State Transitions

- Chat Session: ACTIVE → ENDED (when session times out or user closes)
- User Query: PENDING → PROCESSING → COMPLETED (or ERROR)