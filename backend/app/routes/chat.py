"""Chat routes."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.models.database_session import get_db
from app.models.database import ChatMessage, Document
from app.services.rag_service import rag_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/chat",
    tags=["chat"]
)


class ChatRequest(BaseModel):
    """Chat request model."""
    document_id: int
    query: str


class ChatResponse(BaseModel):
    """Chat response model."""
    user_message: str
    bot_response: str
    relevant_docs: list[str]


@router.post("")
async def send_message(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """Send a chat message."""
    try:
        # If document_id is 0, search across all documents and text entries
        if request.document_id == 0:
            # Retrieve relevant context from all sources
            retrieved_chunks = rag_service.retrieve_similar(
                request.query,
                document_id=None,  # None means search all
                top_k=5
            )
        else:
            # Verify document exists
            document = db.query(Document).filter(Document.id == request.document_id).first()
            
            if not document:
                raise HTTPException(status_code=404, detail="Document not found")
            
            # Retrieve relevant context using RAG (from both PDFs and text entries)
            retrieved_chunks = rag_service.retrieve_similar(
                request.query,
                request.document_id,
                top_k=5  # Increased to include more context from text entries
            )
        
        # Prepare context for LLM
        context = "\n".join([f"- {chunk[0]}" for chunk in retrieved_chunks])
        
        # TODO: Generate response using LLM
        # For now, return a placeholder response
        bot_response = f"Based on the document, I found relevant information about your query. Context:\n{context}"
        
        # Save chat message
        chat_message = ChatMessage(
            user_id=1,  # TODO: Get from authenticated user
            user_message=request.query,
            bot_response=bot_response,
            relevant_document_ids=str(request.document_id) if request.document_id != 0 else "all"
        )
        db.add(chat_message)
        db.commit()
        db.refresh(chat_message)
        
        return {
            "status": "success",
            "user_message": request.query,
            "bot_response": bot_response,
            "relevant_chunks": [chunk[0][:100] + "..." for chunk in retrieved_chunks],
            "timestamp": chat_message.created_at.isoformat()
        }
    except Exception as e:
        logger.error(f"Error sending message: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history/{document_id}")
async def get_chat_history(document_id: int, db: Session = Depends(get_db)):
    """Get chat history for a document."""
    try:
        messages = db.query(ChatMessage).filter(
            ChatMessage.relevant_document_ids.contains(str(document_id))
        ).all()
        
        return {
            "status": "success",
            "messages": [
                {
                    "id": msg.id,
                    "user_message": msg.user_message,
                    "bot_response": msg.bot_response,
                    "created_at": msg.created_at.isoformat()
                }
                for msg in messages
            ]
        }
    except Exception as e:
        logger.error(f"Error getting chat history: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
