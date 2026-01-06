from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.config import settings
from backend.models.query import UserQuery
from backend.models.interaction import ChatInteraction
from backend.db.models import UserQueryDB, ChatInteractionDB, ChatSessionDB, UserInteractionLog
from sqlalchemy.orm import Session
from typing import Dict, Any

# Create database engine
engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def log_interaction(user_query: UserQuery, response_data: Dict[str, Any]):
    """
    Log the user interaction to the database
    """
    db = SessionLocal()
    try:
        # Create a new user query record
        db_user_query = UserQueryDB(
            session_id=user_query.session_id,
            query_text=user_query.message,
            selected_text=user_query.selected_text,
            page_context=user_query.page_context,
            timestamp=user_query.timestamp
        )
        db.add(db_user_query)
        db.commit()
        db.refresh(db_user_query)

        # Create a chat interaction record
        db_chat_interaction = ChatInteractionDB(
            user_query_id=db_user_query.id,
            response_text=response_data["response"],
            response_metadata={
                "sources": response_data["sources"],
                "confidence": response_data["confidence"]
            }
        )
        db.add(db_chat_interaction)
        db.commit()

        # Create a user interaction log record
        db_interaction_log = UserInteractionLog(
            user_query_id=db_user_query.id,
            chat_interaction_id=db_chat_interaction.id
        )
        db.add(db_interaction_log)
        db.commit()

    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

async def create_session(user_id: str = None, page_context: str = None):
    """
    Create a new chat session in the database
    """
    db = SessionLocal()
    try:
        db_session = ChatSessionDB(
            user_id=user_id,
            page_context=page_context
        )
        db.add(db_session)
        db.commit()
        db.refresh(db_session)
        return db_session
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

async def get_chat_history(session_id: str):
    """
    Retrieve chat history for a given session
    """
    db = SessionLocal()
    try:
        # Query for user queries and chat interactions for this session
        user_queries = db.query(UserQueryDB).filter(UserQueryDB.session_id == session_id).all()
        chat_interactions = db.query(ChatInteractionDB).join(UserQueryDB).filter(
            UserQueryDB.session_id == session_id
        ).all()

        # Combine the data to return chat history
        history = []
        for query, interaction in zip(user_queries, chat_interactions):
            history.append({
                "query": query.query_text,
                "response": interaction.response_text,
                "timestamp": query.timestamp
            })

        return history
    except Exception as e:
        raise e
    finally:
        db.close()