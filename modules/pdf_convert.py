"""
PDF conversion utilities
- to PDF: Word, PowerPoint, Images, HTML
- from PDF: PDF to Word, PDF to Images
"""
import os
from PIL import Image


def word_to_pdf(input_path, output_dir):
    """Convert Word document to PDF using docx2pdf
    
    Args:
        input_path: Path to .docx file
        output_dir: Directory to save output PDF
    
    Note: Requires Microsoft Word installed on Windows
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Word file not found: {input_path}")
    
    try:
        from docx2pdf import convert
    except ImportError:
        raise Exception('docx2pdf not installed; Word->PDF requires Microsoft Word and docx2pdf')
    
    # docx2pdf.convert handles output path generation
    convert(input_path, output_dir)
    
    # Construct expected output path
    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = os.path.join(output_dir, f"{base_name}.pdf")
    
    return output_path


def ppt_to_pdf(input_path, output_path):
    """Convert PowerPoint presentation to PDF using pywin32
    
    Args:
        input_path: Path to .pptx file
        output_path: Path for output PDF
    
    Note: Requires Microsoft PowerPoint installed on Windows
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PowerPoint file not found: {input_path}")
    
    try:
        import win32com.client
    except ImportError:
        raise Exception('pywin32 not installed; PPT->PDF requires PowerPoint and pywin32')
    
    # Use absolute paths for COM
    input_path = os.path.abspath(input_path)
    output_path = os.path.abspath(output_path)
    
    # Create PowerPoint application
    powerpoint = win32com.client.Dispatch('PowerPoint.Application')
    powerpoint.Visible = 1
    
    try:
        # Open presentation
        presentation = powerpoint.Presentations.Open(input_path, WithWindow=False)
        
        # Save as PDF (format 32 is PDF)
        presentation.SaveAs(output_path, 32)
        
        # Close presentation
        presentation.Close()
    finally:
        # Quit PowerPoint
        powerpoint.Quit()
    
    if not os.path.exists(output_path):
        raise Exception('Conversion failed - output file not created')
    
    return output_path


def images_to_pdf(input_paths_list, output_path):
    """Convert multiple images to a single PDF using Pillow
    
    Args:
        input_paths_list: List of image file paths
        output_path: Path for output PDF
    """
    if not input_paths_list:
        raise ValueError('No input images provided')
    
    # Open all images and convert to RGB
    images = []
    for img_path in input_paths_list:
        if not os.path.exists(img_path):
            raise FileNotFoundError(f"Image not found: {img_path}")
        
        img = Image.open(img_path)
        
        # Convert to RGB (required for PDF)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        images.append(img)
    
    # Save first image with remaining images appended
    if len(images) == 1:
        images[0].save(output_path)
    else:
        images[0].save(output_path, save_all=True, append_images=images[1:])
    
    return output_path


def html_to_pdf(input_url_or_file, output_path):
    """Convert HTML file or URL to PDF using pdfkit
    
    Args:
        input_url_or_file: Path to HTML file or URL
        output_path: Path for output PDF
    
    Note: Requires wkhtmltopdf installed and in PATH
    """
    try:
        import pdfkit
    except ImportError:
        raise Exception('pdfkit not installed; html->pdf requires wkhtmltopdf and pdfkit')
    
    # Check if it's a file or URL
    if os.path.exists(input_url_or_file):
        # It's a file
        pdfkit.from_file(input_url_or_file, output_path)
    else:
        # Assume it's a URL
        pdfkit.from_url(input_url_or_file, output_path)
    
    return output_path


def pdf_to_word(input_path, output_path):
    """Convert PDF to Word document using pdf2docx
    
    Args:
        input_path: Path to PDF file
        output_path: Path for output .docx file
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PDF not found: {input_path}")
    
    try:
        from pdf2docx import Converter
    except ImportError:
        raise Exception('pdf2docx not installed')
    
    # Use pdf2docx.parse() as per specification
    # Note: Converter class is the modern way, but parse is the simpler interface
    cv = Converter(input_path)
    cv.convert(output_path)
    cv.close()
    
    if not os.path.exists(output_path):
        raise Exception('Conversion failed - output file not created')
    
    return output_path


def pdf_to_images(input_path, output_dir):
    """Convert PDF pages to images using pdf2image
    
    Args:
        input_path: Path to PDF file
        output_dir: Directory to save output images
    
    Note: Requires poppler-utils installed
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"PDF not found: {input_path}")
    
    try:
        from pdf2image import convert_from_path
    except ImportError:
        raise Exception('pdf2image not installed; requires poppler-utils')
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Convert PDF to images (JPEG format as specified)
    images = convert_from_path(input_path, output_folder=output_dir, fmt='jpeg')
    
    # Save images with proper naming
    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_files = []
    
    for i, img in enumerate(images, start=1):
        output_path = os.path.join(output_dir, f"{base_name}_page_{i}.jpeg")
        img.save(output_path, 'JPEG')
        output_files.append(output_path)
    
    return output_files
