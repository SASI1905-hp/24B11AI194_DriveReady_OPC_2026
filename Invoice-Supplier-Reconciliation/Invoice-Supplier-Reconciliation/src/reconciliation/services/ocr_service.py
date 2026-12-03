from pathlib import Path
import fitz

def extract_pdf_text(path: str | Path) -> str:
    doc = fitz.open(path)
    try:
        return "\n".join(page.get_text("text") for page in doc).strip()
    finally:
        doc.close()

def extract_image_text(path: str | Path) -> str:
    try:
        from PIL import Image
        import pytesseract
    except ImportError as exc:
        raise RuntimeError("Install Pillow and pytesseract; install Tesseract OCR separately.") from exc
    return pytesseract.image_to_string(Image.open(path))
