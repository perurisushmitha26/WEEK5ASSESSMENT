from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict, field_validator


class ChatRequest(BaseModel):

    message: str = Field(min_length=1, max_length=2000)

    @field_validator("message")
    @classmethod
    def validate_message(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Message cannot be empty")

        return value


class SessionResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime


class MessageResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    session_id: UUID
    role: str
    content: str
    created_at: datetime


class ChatResponse(BaseModel):

    session_id: UUID
    message: str
    reply: str
