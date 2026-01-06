from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

class ChatSession(BaseModel):
    id: str = str(uuid.uuid4())
    user_id: Optional[str] = None
    session_start: datetime = datetime.now()
    session_end: Optional[datetime] = None
    page_context: Optional[str] = None
    is_active: bool = True

    def end_session(self):
        self.session_end = datetime.now()
        self.is_active = False