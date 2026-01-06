from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, JSON, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import uuid

Base = declarative_base()

class UserInteractionLog(Base):
    __tablename__ = "user_interaction_logs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_query_id = Column(String, nullable=False)
    chat_interaction_id = Column(String, nullable=False)
    feedback_rating = Column(Integer, nullable=True)  # 1-5 star rating
    feedback_text = Column(Text, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)

class ChatSessionDB(Base):
    __tablename__ = "chat_sessions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, nullable=True)
    session_start = Column(DateTime, default=datetime.utcnow)
    session_end = Column(DateTime, nullable=True)
    page_context = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

class UserQueryDB(Base):
    __tablename__ = "user_queries"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String, nullable=False)
    query_text = Column(Text, nullable=False)
    query_embedding = Column(String, nullable=True)  # Could be a vector representation
    timestamp = Column(DateTime, default=datetime.utcnow)
    selected_text = Column(Text, nullable=True)
    page_context = Column(String, nullable=True)

class ChatInteractionDB(Base):
    __tablename__ = "chat_interactions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_query_id = Column(String, nullable=False)
    response_text = Column(Text, nullable=False)
    response_metadata = Column(JSON, default=dict)
    timestamp = Column(DateTime, default=datetime.utcnow)
    response_time_ms = Column(Integer, nullable=True)