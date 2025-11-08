"""
PDF editing utilities using pypdf
- add watermark, protect/unlock
"""
import os
from pypdf import PdfReader, PdfWriter


def watermark_pdf(input_path, watermark_path, output_path):
    """Add watermark to all pages of PDF
    
    Args:
        input_path: Path to input PDF
        watermark_path: Path to PDF containing watermark
        output_path: Path for output PDF
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input PDF not found: {input_path}")
    
    if not os.path.exists(watermark_path):
        raise FileNotFoundError(f"Watermark PDF not found: {watermark_path}")
    
    # Read the input PDF
    reader = PdfReader(input_path)
    writer = PdfWriter()
    
    # Read the watermark PDF (use first page)
    watermark_reader = PdfReader(watermark_path)
    watermark_page = watermark_reader.pages[0]
    
    # Apply watermark to each page
    for page in reader.pages:
        page.merge_page(watermark_page)
        writer.add_page(page)
    
    # Write output
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    return output_path


def protect_pdf(input_path, output_path, password):
    """Protect PDF with password encryption
    
    Args:
        input_path: Path to input PDF
        output_path: Path for output PDF
        password: Password to encrypt PDF
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input PDF not found: {input_path}")
    
    reader = PdfReader(input_path)
    writer = PdfWriter()
    
    # Add all pages
    for page in reader.pages:
        writer.add_page(page)
    
    # Encrypt with password
    writer.encrypt(password)
    
    # Write output
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    return output_path


def unlock_pdf(input_path, output_path, password):
    """Unlock (decrypt) a password-protected PDF
    
    Args:
        input_path: Path to encrypted PDF
        output_path: Path for output PDF
        password: Password to decrypt PDF
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input PDF not found: {input_path}")
    
    reader = PdfReader(input_path)
    
    # Decrypt if encrypted
    if reader.is_encrypted:
        if not reader.decrypt(password):
            raise Exception('Failed to decrypt PDF - incorrect password')
    
    writer = PdfWriter()
    
    # Add all pages (now decrypted)
    for page in reader.pages:
        writer.add_page(page)
    
    # Write output (without encryption)
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    return output_path
