from pathlib import Path
from pypdf import PdfReader
import sys
import pdfplumber

print(sys.executable)



def read_pdf(file_path: str | Path) -> str:
    """
    Extract text from an entire PDF document. Returns the extracted text as one string. 
    """
    reader = PdfReader(file_path)
    pages = []
    pages.append("file path is:" + file_path)
    for i, page in enumerate(reader.pages):
        text = page.extract_text(extraction_mode="layout")
        pages.append(f"\n--- Page {i + 1} ---\n{text}")
    return "\n".join(pages)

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

def read_pdf_table(file_path :str):
    """
    Extract tables using pdf_plumber
    """
    with pdfplumber.open(file_path) as pdf:
        for page in pdf:
            page.extrac