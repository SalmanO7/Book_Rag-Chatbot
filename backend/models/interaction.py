from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
import uuid

class ChatInteraction(BaseModel):
    id: str = str(uuid.uuid4())
    user_query_id: str
    response_text: str
    response_metadata: Dict[str, Any] = {}
    timestamp: datetime = datetime.now()
    response_time_ms: Optional[int] = None

class ChatMessage(BaseModel):
    id: str = str(uuid.uuid4())
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = datetime.now()