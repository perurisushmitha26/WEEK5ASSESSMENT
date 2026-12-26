from uuid import UUID
from .models import ChatSession , Message

from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from .database import get_db
from .models import ChatSession, Message
from .schemas import (
    ChatRequest,
    ChatResponse,
    SessionResponse,
    MessageResponse
)
from .auth import verify_api_key
from .config import Settings, get_settings
from .llm import GeminiLLM


router = APIRouter()


def get_llm_client(
    settings: Settings = Depends(get_settings)
):
    return GeminiLLM(
        api_key=settings.gemini_api_key,
        model=settings.gemini_model
    )


# POST /sessions
@router.post(
    "/sessions",
    response_model=SessionResponse,
    status_code=201,
    dependencies=[Depends(require_api_key)]
)
async def create_session(
    db: Session = Depends(get_db)
):

    session = ChatSession()

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


# POST /sessions/{id}/chat
@router.post(
    "/sessions/{session_id}/chat",
    response_model=ChatResponse,
    dependencies=[Depends(require_api_key)]
)
async def chat(
    session_id: UUID,
    request: ChatRequest,
    db: Session = Depends(get_db),
    llm: GeminiLLM = Depends(get_llm_client)
):

    if len(request.message) > 2000:
        raise HTTPException(
            status_code=413,
            detail="Message exceeds 2000 characters"
        )

    session = db.query(ChatSession).filter(
        ChatSession.id == session_id
    ).first()

    if not session:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    try:
        reply = await llm.generate_reply(request.message)

        if not reply or not reply.strip():
            raise RuntimeError("Empty LLM response")

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail="LLM service failed"
        ) from exc

    try:
        user_message = Message(
            session_id=session.id,
            role="user",
            content=request.message
        )

        assistant_message = Message(
            session_id=session.id,
            role="assistant",
            content=reply
        )

        db.add_all([user_message, assistant_message])
        db.commit()

    except Exception:
        db.rollback()
        raise

    return ChatResponse(
        session_id=session.id,
        message=request.message,
        reply=reply
    )


# GET /sessions/{id}/messages
@router.get(
    "/sessions/{session_id}/messages",
    response_model=list[MessageResponse],
    dependencies=[Depends(require_api_key)]
)
async def get_messages(
    session_id: UUID,
    db: Session = Depends(get_db)
):

    session = db.query(ChatSession).filter(
        ChatSession.id == session_id
    ).first()

    if not session:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return db.query(Message).filter(
        Message.session_id == session_id
    ).order_by(Message.id.asc()).all()
