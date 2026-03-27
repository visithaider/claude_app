from pydantic import Field
from markitdown import MarkItDown, StreamInfo
from typing import Optional
import os


def document_path_to_markdown(
    file_path: str = Field(description="Path to the document file (PDF or DOCX) to convert to markdown"),
) -> str:
    """Converts a document file (PDF or DOCX) located at the given path to markdown-formatted text.

    Reads a document file from the specified path and converts its contents to markdown format.
    Supports both PDF and DOCX file formats.

    When to use:
    - When you have a file path to a document and want to convert its contents to markdown
    - When you need to extract text content from PDF or DOCX files

    When not to use:
    - For file formats other than PDF or DOCX
    - When you already have the binary content of the document (use binary_document_to_markdown instead)

    Examples:
    >>> document_path_to_markdown("/path/to/document.pdf")
    "# Document Title\\n\\nContent of the document..."
    >>> document_path_to_markdown("/path/to/document.docx")
    "# Document Title\\n\\nContent of the document..."
    """
    # Validate input
    if file_path is None:
        raise TypeError("File path must be a string")

    if not isinstance(file_path, str):
        raise TypeError("File path must be a string")

    if not file_path:
        raise ValueError("File path cannot be empty")

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found at path: {file_path}")

    # Determine file extension
    _, ext = os.path.splitext(file_path)
    ext = ext.lower().lstrip('.')

    if ext not in ['pdf', 'docx']:
        raise ValueError(f"Unsupported file type: {ext}. Supported types are: pdf, docx")

    # Convert using MarkItDown by passing the file path directly
    md = MarkItDown()
    stream_info = StreamInfo(extension=ext)

    try:
        result = md.convert(file_path, stream_info=stream_info)
        return result.text_content
    except Exception as e:
        # Handle empty files or files that can't be converted
        return ""