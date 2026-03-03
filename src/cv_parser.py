import pdfplumber
import re


def extract_text_from_pdf(file_path: str) -> str:
    """Extract and clean text from a PDF file."""
    pages = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text)

    raw = "\n\n".join(pages)
    return _clean(raw)


def extract_text_from_bytes(pdf_bytes: bytes) -> str:
    """Extract and clean text from PDF bytes (e.g. from Streamlit file uploader)."""
    import io
    pages = []
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                pages.append(text)

    raw = "\n\n".join(pages)
    return _clean(raw)


def _clean(text: str) -> str:
    # Collapse 3+ newlines into two
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Strip leading/trailing whitespace per line
    lines = [line.rstrip() for line in text.splitlines()]
    return "\n".join(lines).strip()
