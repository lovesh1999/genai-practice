"""Module for parsing Word and PDF files."""
from docx import Document
from PyPDF2 import PdfReader
import os


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from a PDF file.
    
    Args:
        file_path: Path to the PDF file
    
    Returns:
        Extracted text from the PDF
    """
    text = ""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PdfReader(file)
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text()
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    return text.strip()


def extract_text_from_docx(file_path: str) -> str:
    """
    Extract text from a Word (.docx) file.
    
    Args:
        file_path: Path to the Word file
    
    Returns:
        Extracted text from the document
    """
    text = ""
    try:
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        
        # Extract text from tables if any
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
    except Exception as e:
        raise Exception(f"Error extracting text from DOCX: {str(e)}")
    
    return text.strip()


def extract_text_from_file(file_path: str) -> str:
    """
    Extract text from a file based on its extension.
    
    Args:
        file_path: Path to the file
    
    Returns:
        Extracted text from the file
    """
    _, file_extension = os.path.splitext(file_path)
    file_extension = file_extension.lower()
    
    if file_extension == '.pdf':
        return extract_text_from_pdf(file_path)
    elif file_extension == '.docx':
        return extract_text_from_docx(file_path)
    else:
        raise Exception(f"Unsupported file format: {file_extension}")


def split_text_into_chunks(text: str, chunk_size: int = 500) -> list:
    """
    Split text into chunks for better vector storage.
    
    Args:
        text: The text to split
        chunk_size: Size of each chunk (approximate)
    
    Returns:
        List of text chunks
    """
    chunks = []
    words = text.split()
    current_chunk = []
    current_size = 0
    
    for word in words:
        current_chunk.append(word)
        current_size += len(word) + 1
        
        if current_size >= chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_size = 0
    
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    
    return chunks
