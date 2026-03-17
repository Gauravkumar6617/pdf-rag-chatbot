from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re

def clean_text(text: str) -> str:
    """
    Clean corrupted/garbled text from PDF extraction
    Removes null bytes, weird Unicode characters, and normalizes spacing
    """
    # Remove null bytes and control characters
    text = re.sub(r'\x00+', '', text)
    text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)
    
    # Fix spaced-out characters (e.g., 'A B C' → 'ABC')
    text = re.sub(r'(\w)\s+(?=[^\s])', r'\1', text)
    
    # Normalize multiple spaces to single space
    text = re.sub(r' +', ' ', text)
    
    # Clean up line breaks
    text = re.sub(r'\n\s*\n+', '\n\n', text)
    
    return text.strip()

def load_and_splitPdf(file_path: str):
    """
    Step 1: Load the PDF from disk
    Step 2: Clean corrupted text
    Step 3: Split it into small overlapping chunks
    Returns a list of chunk objects, each with .page_content
    """

    # PyPDFLoader reads the PDF page by page
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    
    # Clean text in each page
    for page in pages:
        page.page_content = clean_text(page.page_content)
    
    # RecursiveCharacterTextSplitter cuts pages into smaller chunks
    # chunk_size=500  → each chunk is max 500 characters
    # chunk_overlap=50 → chunks share 50 chars with the next chunk
    #                    (so context isn't cut off at boundaries)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    # Split all pages into chunks
    chunks = splitter.split_documents(pages)

    return chunks
