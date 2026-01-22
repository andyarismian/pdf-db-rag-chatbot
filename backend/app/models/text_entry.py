"""Text entry model for database storage."""
from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.models.database import Base


class TextEntry(Base):
    """Text entry model."""
    __tablename__ = "text_entries"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    status = Column(String(50), default="indexed")  # indexed, processing, failed, pending
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Index for faster queries
    __table_args__ = (
        Index('idx_text_entry_status', 'status'),
        Index('idx_text_entry_created_at', 'created_at'),
    )
