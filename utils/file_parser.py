"""File Parser Module - Extract text from various contract formats"""

import pdfplumber
from docx import Document
import re
from typing import Optional, Tuple


def extract_text(uploaded_file) -> Optional[str]:
    """Extract text from PDF, DOCX, or TXT files"""
    try:
        ext = uploaded_file.name.split(".")[-1].lower()

        if ext == "pdf":
            return _extract_from_pdf(uploaded_file)
        elif ext in ["docx", "doc"]:
            return _extract_from_docx(uploaded_file)
        elif ext == "txt":
            return _extract_from_txt(uploaded_file)
        else:
            return None
    except Exception as e:
        raise Exception(f"Error parsing file: {str(e)}")


def _extract_from_pdf(uploaded_file) -> str:
    """Extract text from PDF files"""
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page_num, page in enumerate(pdf.pages):
            page_text = page.extract_text()
            if page_text:
                text += f"\n--- PAGE {page_num + 1} ---\n"
                text += page_text + "\n"
    return text


def _extract_from_docx(uploaded_file) -> str:
    """Extract text from DOCX files"""
    doc = Document(uploaded_file)
    text = ""
    for para in doc.paragraphs:
        if para.text.strip():
            text += para.text + "\n"
    
    # Extract from tables
    for table in doc.tables:
        for row in table.rows:
            row_text = " | ".join(cell.text for cell in row.cells)
            if row_text.strip():
                text += row_text + "\n"
    
    return text


def _extract_from_txt(uploaded_file) -> str:
    """Extract text from TXT files"""
    return uploaded_file.read().decode("utf-8")


def preprocess_text(text: str) -> str:
    """Clean and normalize contract text"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove common artifacts
    text = re.sub(r'Page \d+', '', text)
    text = re.sub(r'www\S+', '', text)
    
    return text.strip()


def segment_into_clauses(text: str) -> list:
    """Segment contract text into clauses"""
    # Split by common clause patterns
    clause_patterns = [
        r'(?:^|\n)(\d+\.?\s+[A-Z][^\.]*\.)',  # Numbered clauses
        r'(?:^|\n)(CLAUSE\s+\d+.*?)(?=\n(?:CLAUSE|\d+\.|$))',  # CLAUSE X format
        r'(?:^|\n)([A-Z\s]+:)',  # Section headers
    ]
    
    clauses = []
    current_pos = 0
    
    for pattern in clause_patterns:
        matches = list(re.finditer(pattern, text, re.MULTILINE | re.IGNORECASE))
        for match in matches:
            if match.start() >= current_pos:
                clauses.append(match.group(1).strip())
                current_pos = match.end()
    
    if not clauses:
        # Fallback: split by double newlines
        clauses = [clause.strip() for clause in text.split('\n\n') if clause.strip()]
    
    return clauses


def extract_metadata(text: str) -> dict:
    """Extract key metadata from contract"""
    metadata = {
        "parties": extract_parties(text),
        "dates": extract_dates(text),
        "amounts": extract_amounts(text),
        "jurisdiction": extract_jurisdiction(text),
    }
    return metadata


def extract_parties(text: str) -> list:
    """Extract party names from contract"""
    parties = []
    
    # Common patterns for party identification
    patterns = [
        r'(?:between|among)\s+([^,\n]+)\s+and\s+([^,\n\.]+)',
        r'(?:this\s+)?(?:agreement|contract)\s+(?:is )?(?:made\s+)?(?:between|among)?\s*[:\s]*([^,\n]+)',
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            if isinstance(match, tuple):
                parties.extend([p.strip() for p in match if p.strip()])
            else:
                parties.append(match.strip())
    
    return list(set(parties))[:5]  # Return unique parties


def extract_dates(text: str) -> list:
    """Extract important dates from contract"""
    date_pattern = r'\b(\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4})\b'
    dates = re.findall(date_pattern, text, re.IGNORECASE)
    return list(set(dates))[:5]


def extract_amounts(text: str) -> list:
    """Extract monetary amounts from contract"""
    amount_pattern = r'(?:Rs\.?|₹|USD|$|€)\s*(\d+(?:,\d{3})*(?:\.\d{2})?)'
    amounts = re.findall(amount_pattern, text, re.IGNORECASE)
    return list(set(amounts))[:10]


def extract_jurisdiction(text: str) -> Optional[str]:
    """Extract jurisdiction/governing law"""
    jurisdiction_patterns = [
        r'(?:governed\s+by|jurisdiction\s+of)\s+(?:the\s+)?([^,\n\.]+)',
        r'(?:laws?)\s+of\s+([^,\n\.]+)',
    ]
    
    for pattern in jurisdiction_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).strip()
    
    return None
