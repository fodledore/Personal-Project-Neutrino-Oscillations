from pathlib import Path
from pypdf import PdfReader


def read_pdf(file_path: str | Path) -> str:
    """
    Extract text from an entire PDF document.
    """
    ...
    reader  = PdfReader(file_path)
    page = reader.pages[0]
    return page.extract_text()

def read_pdf_layout(file_path):
    """
    Extract text from an entire PDF document, with chosen layout. 
    """
    reader  = PdfReader(file_path)
    page = reader.pages[0]
    return page.extract_text(extraction_mode="layout")

def read_pdf_page(
    file_path: str | Path,
    page_number: int = 0
) -> str:
    """
    Extract text from a specific PDF page.
    Page numbering starts at 0.
    """
    ...
    reader  = PdfReader(file_path)
    page = reader.pages[page_number]
    return page.extract_text()

print(read_pdf_page("data/raw/nufit61.pdf"))




