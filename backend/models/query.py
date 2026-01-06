from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
import uuid

class UserQuery(BaseModel):
    message: str
    session_id: str
    selected_text: Optional[str] = None
    page_context: Optional[str] = None
    timestamp: datetime = datetime.now()

class ChatResponse(BaseModel):
    response: str
    sources: List[str] = []
    confidence: float = 0.0
    session_id: str
    query_id: Optional[str] = None