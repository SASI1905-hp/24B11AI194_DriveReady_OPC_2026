from pathlib import Path
from .ocr_service import extract_pdf_text, extract_image_text

def extract_document_text(path):
    path = Path(path)
    if path.suffix.lower() == ".pdf":
        text = extract_pdf_text(path)
        if not text:
            raise ValueError("No embedded text. Scanned PDF OCR fallback must be configured.")
        return text
    if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".tif", ".tiff"}:
        return extract_image_text(path)
    raise ValueError("Supported formats: PDF, PNG, JPG, JPEG, TIFF.")
