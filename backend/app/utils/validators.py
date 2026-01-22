"""Validation utilities."""
from typing import Optional
import re


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_filename(filename: str) -> bool:
    """Validate filename."""
    # Allow alphanumeric, spaces, dashes, underscores, dots
    pattern = r'^[\w\s\-\.]+$'
    return re.match(pattern, filename) is not None


def validate_pdf_file(filename: str) -> bool:
    """Validate if file is PDF."""
    return filename.lower().endswith('.pdf')
