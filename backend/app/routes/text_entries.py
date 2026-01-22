"""Text entries routes."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.models.database_session import get_db
from app.models.text_entry import TextEntry
from app.services.rag_service import rag_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/text-entries",
    tags=["text-entries"]
)


class TextEntryCreate(BaseModel):
    """Text entry creation model."""
    content: str


class TextEntryUpdate(BaseModel):
    """Text entry update model."""
    content: str


@router.post("")
async def create_text_entry(
    entry: TextEntryCreate,
    db: Session = Depends(get_db)
):
    """Create a new text entry and index it."""
    try:
        # Create entry
        text_entry = TextEntry(
            content=entry.content,
            status="processing"
        )
        db.add(text_entry)
        db.commit()
        db.refresh(text_entry)
        
        # Index to vector store
        try:
            embedding = rag_service.encode_text(entry.content)
            # Store with negative ID to distinguish from documents
            rag_service.store_embedding(
                document_id=-text_entry.id,  # Negative to distinguish from PDF docs
                chunk_index=0,
                chunk_text=entry.content,
                embedding=embedding
            )
            
            text_entry.status = "indexed"
            db.commit()
        except Exception as e:
            logger.error(f"Error indexing text entry: {str(e)}")
            text_entry.status = "failed"
            db.commit()
            raise
        
        return {
            "status": "success",
            "message": "Text entry created and indexed",
            "entry": {
                "id": text_entry.id,
                "content": text_entry.content,
                "status": text_entry.status,
                "created_at": text_entry.created_at.isoformat()
            }
        }
    except Exception as e:
        logger.error(f"Error creating text entry: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("")
async def list_text_entries(db: Session = Depends(get_db)):
    """List all text entries."""
    try:
        entries = db.query(TextEntry).order_by(TextEntry.created_at.desc()).all()
        
        return {
            "status": "success",
            "entries": [
                {
                    "id": entry.id,
                    "content": entry.content,
                    "status": entry.status,
                    "created_at": entry.created_at.isoformat(),
                    "updated_at": entry.updated_at.isoformat() if entry.updated_at else None
                }
                for entry in entries
            ]
        }
    except Exception as e:
        logger.error(f"Error listing text entries: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{entry_id}")
async def get_text_entry(entry_id: int, db: Session = Depends(get_db)):
    """Get a specific text entry."""
    try:
        entry = db.query(TextEntry).filter(TextEntry.id == entry_id).first()
        
        if not entry:
            raise HTTPException(status_code=404, detail="Text entry not found")
        
        return {
            "id": entry.id,
            "content": entry.content,
            "status": entry.status,
            "created_at": entry.created_at.isoformat(),
            "updated_at": entry.updated_at.isoformat() if entry.updated_at else None
        }
    except Exception as e:
        logger.error(f"Error getting text entry: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{entry_id}")
async def update_text_entry(
    entry_id: int,
    entry_update: TextEntryUpdate,
    db: Session = Depends(get_db)
):
    """Update a text entry."""
    try:
        entry = db.query(TextEntry).filter(TextEntry.id == entry_id).first()
        
        if not entry:
            raise HTTPException(status_code=404, detail="Text entry not found")
        
        # Update content
        entry.content = entry_update.content
        entry.status = "processing"
        db.commit()
        
        # Re-index to vector store
        try:
            # Clear old embedding
            rag_service.clear_embeddings(-entry_id)
            
            # Create new embedding
            embedding = rag_service.encode_text(entry_update.content)
            rag_service.store_embedding(
                document_id=-entry.id,
                chunk_index=0,
                chunk_text=entry_update.content,
                embedding=embedding
            )
            
            entry.status = "indexed"
            db.commit()
        except Exception as e:
            logger.error(f"Error re-indexing text entry: {str(e)}")
            entry.status = "failed"
            db.commit()
            raise
        
        return {
            "status": "success",
            "message": "Text entry updated and re-indexed",
            "entry": {
                "id": entry.id,
                "content": entry.content,
                "status": entry.status,
                "updated_at": entry.updated_at.isoformat() if entry.updated_at else None
            }
        }
    except Exception as e:
        logger.error(f"Error updating text entry: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{entry_id}")
async def delete_text_entry(entry_id: int, db: Session = Depends(get_db)):
    """Delete a text entry."""
    try:
        entry = db.query(TextEntry).filter(TextEntry.id == entry_id).first()
        
        if not entry:
            raise HTTPException(status_code=404, detail="Text entry not found")
        
        # Clear embeddings
        rag_service.clear_embeddings(-entry_id)
        
        # Delete from database
        db.delete(entry)
        db.commit()
        
        return {
            "status": "success",
            "message": "Text entry deleted successfully"
        }
    except Exception as e:
        logger.error(f"Error deleting text entry: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
