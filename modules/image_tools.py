"""
Image tools for File-Fusion
- conversions (PNG/JPG/WEBP)
- compress, resize, crop, rotate, watermark
Uses Pillow (PIL)
Note: JPG and JPEG are treated as the same format
"""
from PIL import Image, ImageDraw, ImageFont
import os


def convert_image(input_path, output_path, out_format):
    """Convert image to specified format
    
    Args:
        input_path: Path to input image
        output_path: Path for output image
        out_format: Output format (PNG, JPG/JPEG, WEBP)
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    img = Image.open(input_path)
    
    # Normalize format
    out_format = out_format.upper()
    if out_format == 'JPG':
        out_format = 'JPEG'
    
    # Convert to RGB for JPEG if needed
    if out_format == 'JPEG' and img.mode in ('RGBA', 'LA', 'P'):
        background = Image.new('RGB', img.size, (255, 255, 255))
        if img.mode == 'P':
            img = img.convert('RGBA')
        background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
        img = background
    
    img.save(output_path, format=out_format)
    return output_path


def compress_image(input_path, output_path, quality=85):
    """Compress image with specified quality
    
    Args:
        input_path: Path to input image
        output_path: Path for output image
        quality: Compression quality (1-100)
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    img = Image.open(input_path)
    
    # Ensure RGB for JPEG
    if img.mode in ('RGBA', 'LA', 'P'):
        img = img.convert('RGB')
    
    img.save(output_path, quality=quality)
    return output_path


def resize_image(input_path, output_path, width, height):
    """Resize image to specified dimensions
    
    Args:
        input_path: Path to input image
        output_path: Path for output image
        width: Target width in pixels
        height: Target height in pixels
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    img = Image.open(input_path)
    resized = img.resize((width, height))
    resized.save(output_path)
    return output_path


def rotate_image(input_path, output_path, angle):
    """Rotate image by specified angle
    
    Args:
        input_path: Path to input image
        output_path: Path for output image
        angle: Rotation angle in degrees (clockwise)
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    img = Image.open(input_path)
    rotated = img.rotate(angle, expand=True)
    rotated.save(output_path)
    return output_path


def crop_image(input_path, output_path, box):
    """Crop image to specified box
    
    Args:
        input_path: Path to input image
        output_path: Path for output image
        box: Tuple (left, upper, right, lower)
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    img = Image.open(input_path)
    cropped = img.crop(box)
    cropped.save(output_path)
    return output_path


def watermark_image(input_path, output_path, text):
    """Add text watermark to image
    
    Args:
        input_path: Path to input image
        output_path: Path for output image
        text: Watermark text to add
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    img = Image.open(input_path)
    
    # Create drawing context
    draw = ImageDraw.Draw(img)
    
    # Try to load a nice font, fall back to default
    try:
        font = ImageFont.truetype('arial.ttf', 36)
    except Exception:
        try:
            font = ImageFont.truetype('Arial.ttf', 36)
        except Exception:
            font = ImageFont.load_default()
    
    # Get text size using textbbox (textsize is deprecated)
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Position watermark at bottom-right
    x = img.size[0] - text_width - 10
    y = img.size[1] - text_height - 10
    
    # Draw text with semi-transparent white
    draw.text((x, y), text, fill=(255, 255, 255, 128), font=font)
    
    img.save(output_path)
    return output_path
