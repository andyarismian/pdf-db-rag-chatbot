"""API response utilities."""
from typing import Any, Optional, List
from pydantic import BaseModel


class ApiResponse(BaseModel):
    """Standard API response."""
    status: str
    message: str
    data: Optional[Any] = None


class PaginationParams(BaseModel):
    """Pagination parameters."""
    page: int = 1
    page_size: int = 10
    
    @property
    def skip(self) -> int:
        return (self.page - 1) * self.page_size
    
    @property
    def limit(self) -> int:
        return self.page_size
