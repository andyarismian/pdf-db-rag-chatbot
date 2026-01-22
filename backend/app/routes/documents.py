"""Document routes."""
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database_session import get_db
from app.models.database import Document
from app.services.pdf_service import pdf_service
from app.services.rag_service import rag_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/documents",
    tags=["documents"]
)


@router.post("/upload")
async def upload_pdf(
    files: list[UploadFile] = File(...),
    db: Session = Depends(get_db)
):
    """Upload PDF file(s)."""
    uploaded_files = []
    
    try:
        for file in files:
            if not file.filename.endswith('.pdf'):
                raise HTTPException(status_code=400, detail="Only PDF files are allowed")
            
            # Save file
            content = await file.read()
            file_path = await pdf_service.save_uploaded_file(content, file.filename)
            
            # Extract text
            text, num_pages = pdf_service.extract_text_from_pdf(file_path)
            
            # Save to database
            document = Document(
                filename=file.filename,
                original_filename=file.filename,
                file_path=file_path,
                file_size=len(content),
                content=text,
                num_pages=num_pages,
                user_id=1  # TODO: Get from authenticated user
            )
            db.add(document)
            db.commit()
            db.refresh(document)
            
            # Create embeddings
            chunks = pdf_service.chunk_text(text)
            for idx, chunk in enumerate(chunks):
                embedding = rag_service.encode_text(chunk)
                rag_service.store_embedding(document.id, idx, chunk, embedding)
            
            uploaded_files.append({
                "id": document.id,
                "filename": document.filename,
                "pages": document.num_pages,
                "size": document.file_size
            })
        
        return {
            "status": "success",
            "message": f"Uploaded {len(uploaded_files)} file(s)",
            "files": uploaded_files
        }
    except Exception as e:
        logger.error(f"Error uploading PDF: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("")
async def list_documents(db: Session = Depends(get_db)):
    """List all uploaded documents."""
    try:
        documents = db.query(Document).filter(Document.user_id == 1).all()  # TODO: Filter by user
        
        return {
            "status": "success",
            "documents": [
                {
                    "id": doc.id,
                    "filename": doc.filename,
                    "pages": doc.num_pages,
                    "size": doc.file_size,
                    "created_at": doc.created_at.isoformat()
                }
                for doc in documents
            ]
        }
    except Exception as e:
        logger.error(f"Error listing documents: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    """Delete a document."""
    try:
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # Delete file
        pdf_service.delete_file(document.file_path)
        
        # Clear embeddings
        rag_service.clear_embeddings(document_id)
        
        # Delete from database
        db.delete(document)
        db.commit()
        
        return {
            "status": "success",
            "message": "Document deleted successfully"
        }
    except Exception as e:
        logger.error(f"Error deleting document: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{document_id}")
async def get_document(document_id: int, db: Session = Depends(get_db)):
    """Get document details."""
    try:
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return {
            "id": document.id,
            "filename": document.filename,
            "pages": document.num_pages,
            "size": document.file_size,
            "created_at": document.created_at.isoformat()
        }
    except Exception as e:
        logger.error(f"Error getting document: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
