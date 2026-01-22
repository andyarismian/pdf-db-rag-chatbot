"""PDF processing service."""
import os
from pathlib import Path
from typing import Optional, List
import fitz  # PyMuPDF
from app.config import settings
import logging

logger = logging.getLogger(__name__)


class PDFService:
    """Service untuk process PDF files."""

    def __init__(self):
        self.upload_folder = Path(settings.UPLOAD_FOLDER)
        self.upload_folder.mkdir(parents=True, exist_ok=True)

    async def save_uploaded_file(self, file_content: bytes, filename: str) -> str:
        """Save uploaded PDF file."""
        try:
            file_path = self.upload_folder / filename
            with open(file_path, "wb") as f:
                f.write(file_content)
            logger.info(f"File saved: {file_path}")
            return str(file_path)
        except Exception as e:
            logger.error(f"Error saving file: {str(e)}")
            raise

    def extract_text_from_pdf(self, file_path: str) -> tuple[str, int]:
        """Extract text from PDF file.
        
        Returns:
            Tuple of (extracted_text, num_pages)
        """
        try:
            with fitz.open(file_path) as pdf:
                text = ""
                for page_num in range(len(pdf)):
                    page = pdf[page_num]
                    text += f"\n--- Page {page_num + 1} ---\n"
                    text += page.get_text()
                
                return text, len(pdf)
        except Exception as e:
            logger.error(f"Error extracting text from PDF: {str(e)}")
            raise

    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Split text into chunks for embedding.
        
        Args:
            text: Text to chunk
            chunk_size: Size of each chunk
            overlap: Overlap between chunks
            
        Returns:
            List of text chunks
        """
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap
            
        return chunks

    def delete_file(self, file_path: str) -> bool:
        """Delete a PDF file."""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                logger.info(f"File deleted: {file_path}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error deleting file: {str(e)}")
            raise


# Create service instance
pdf_service = PDFService()
