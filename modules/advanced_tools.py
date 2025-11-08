"""
Advanced tools: OCR and background removal
- OCR: using pdf2image + pytesseract
- Background removal: rembg
"""
import os
from PIL import Image


def ocr_pdf(input_path, output_pdf_path):
    """Extract text from PDF using OCR and create searchable PDF
    
    Args:
        input_path: Path to input PDF
        output_pdf_path: Path for output searchable PDF
    
    Note: This is complex - converts PDF to images, runs OCR, creates new PDF
    Requires poppler-utils and Tesseract-OCR installed
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PDF not found: {input_path}")
    
    try:
        from pdf2image import convert_from_path
    except ImportError:
        raise Exception('pdf2image not installed; requires poppler-utils')
    
    try:
        import pytesseract
    except ImportError:
        raise Exception('pytesseract not installed; requires Tesseract-OCR')
    
    # Convert PDF pages to images
    images = convert_from_path(input_path)
    
    if not images:
        raise Exception('No images extracted from PDF')
    
    # Use pytesseract to create searchable PDF
    # image_to_pdf_or_hocr creates a PDF with invisible text layer
    pdf_parts = []
    
    for i, img in enumerate(images):
        # Convert image to PDF with OCR text layer
        pdf_bytes = pytesseract.image_to_pdf_or_hocr(img, extension='pdf')
        pdf_parts.append(pdf_bytes)
    
    # Merge all PDF parts
    if len(pdf_parts) == 1:
        # Single page - just write it
        with open(output_pdf_path, 'wb') as f:
            f.write(pdf_parts[0])
    else:
        # Multiple pages - need to merge PDFs
        try:
            from pypdf import PdfWriter, PdfReader
            from io import BytesIO
        except ImportError:
            raise Exception('pypdf not installed')
        
        writer = PdfWriter()
        
        for pdf_bytes in pdf_parts:
            reader = PdfReader(BytesIO(pdf_bytes))
            for page in reader.pages:
                writer.add_page(page)
        
        with open(output_pdf_path, 'wb') as f:
            writer.write(f)
    
    return output_pdf_path


def remove_bg(input_path, output_path):
    """Remove background from image using rembg
    
    Args:
        input_path: Path to input image
        output_path: Path for output image (PNG with transparency)
    
    Note: Requires rembg and onnxruntime installed
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Image not found: {input_path}")
    
    try:
        from rembg import remove
    except ImportError:
        raise Exception('rembg not installed; install with: pip install rembg')
    
    # Open image
    input_img = Image.open(input_path)
    
    # Remove background
    output_img = remove(input_img)
    
    # Save result
    output_img.save(output_path)
    
    return output_path
