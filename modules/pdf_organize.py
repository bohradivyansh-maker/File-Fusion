"""
PDF organize utilities using pypdf
- merge, split, extract pages, rotate pages
"""
from pypdf import PdfReader, PdfWriter
import os


def merge_pdfs(input_paths_list, output_path):
    """Merge multiple PDFs into one
    
    Args:
        input_paths_list: List of PDF file paths to merge
        output_path: Path for the merged output PDF
    """
    if not input_paths_list:
        raise ValueError('No input files provided')
    
    writer = PdfWriter()
    
    for pdf_path in input_paths_list:
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF not found: {pdf_path}")
        
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            writer.add_page(page)
    
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    return output_path


def split_pdf(input_path, output_dir):
    """Split PDF into individual pages
    
    Args:
        input_path: Path to input PDF
        output_dir: Directory to save split pages
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PDF not found: {input_path}")
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    reader = PdfReader(input_path)
    base_name = os.path.splitext(os.path.basename(input_path))[0]
    
    output_files = []
    
    for page_num, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        
        output_path = os.path.join(output_dir, f"{base_name}_page_{page_num}.pdf")
        
        with open(output_path, 'wb') as output_file:
            writer.write(output_file)
        
        output_files.append(output_path)
    
    return output_files


def extract_pages(input_path, output_path, page_ranges):
    """Extract specific pages from PDF
    
    Args:
        input_path: Path to input PDF
        output_path: Path for output PDF
        page_ranges: List of page numbers or ranges [(1,3), (5,7)] (1-based)
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PDF not found: {input_path}")
    
    reader = PdfReader(input_path)
    writer = PdfWriter()
    
    for page_range in page_ranges:
        if isinstance(page_range, tuple):
            start, end = page_range
            for page_num in range(start, end + 1):
                if 1 <= page_num <= len(reader.pages):
                    writer.add_page(reader.pages[page_num - 1])
        else:
            # Single page number
            if 1 <= page_range <= len(reader.pages):
                writer.add_page(reader.pages[page_range - 1])
    
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    return output_path


def rotate_pdf_pages(input_path, output_path, angle):
    """Rotate all pages in PDF by specified angle
    
    Args:
        input_path: Path to input PDF
        output_path: Path for output PDF
        angle: Rotation angle (90, 180, 270, or -90, -180, -270)
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PDF not found: {input_path}")
    
    reader = PdfReader(input_path)
    writer = PdfWriter()
    
    for page in reader.pages:
        # Use rotate() method which rotates clockwise
        page.rotate(angle)
        writer.add_page(page)
    
    with open(output_path, 'wb') as output_file:
        writer.write(output_file)
    
    return output_path
