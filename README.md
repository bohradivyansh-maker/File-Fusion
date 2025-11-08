# File-Fusion 🚀

**All-in-one PDF & Image utility application for Windows**

## Quick Start

### Running the Application
```powershell
D:\Pyfile\.venv\Scripts\python.exe main.py
```

### Windows Context Menu Integration

**To add "Open with File-Fusion" to right-click menu:**

1. Right-click `register_context_menu.ps1`
2. Select "Run as Administrator"
3. Follow the prompts

Now you can right-click any supported file (PNG, JPG, PDF, DOCX, PPTX) and open it directly in File-Fusion!

**To remove context menu entries:**
- Run `unregister_context_menu.ps1` as Administrator

### Building Standalone .exe

```powershell
.\build.ps1
```

The `.exe` will be created in the `dist` folder.

## Features

### 📷 Image Tools
- **Convert**: PNG ↔ JPG ↔ WEBP
- **Compress**: Reduce file size with quality control
- **Resize**: Change image dimensions
- **Rotate**: Rotate images by any angle
- **Crop**: Crop to specific dimensions
- **Watermark**: Add text watermarks

### 📄 PDF Organize
- **Merge**: Combine multiple PDFs
- **Split**: Split PDF into individual pages
- **Extract**: Extract specific page ranges
- **Rotate**: Rotate all pages

### 🔄 Convert to PDF
- Word (DOCX) → PDF
- PowerPoint (PPTX) → PDF
- Images → PDF
- HTML → PDF (requires wkhtmltopdf)

### 📤 Convert from PDF
- PDF → Word (DOCX)
- PDF → Images (JPEG)

### 🔒 PDF Edit & Secure
- Add watermarks
- Password protect PDFs
- Unlock encrypted PDFs

### 🤖 Advanced Tools
- **OCR**: Create searchable PDFs (requires Tesseract-OCR)
- **Remove Background**: AI-powered background removal

## System Requirements

**Python Packages** (already installed):
- customtkinter, Pillow, pypdf, pdf2image, pdf2docx, docx2pdf
- pywin32, pdfkit, rembg, pytesseract, reportlab, PyInstaller

**External Tools** (optional):
- Microsoft Office (for Word/PPT conversions)
- [Poppler](https://github.com/oschwartz10612/poppler-windows/releases/) (for PDF → Images)
- [wkhtmltopdf](https://wkhtmltopdf.org/downloads.html) (for HTML → PDF)
- [Tesseract-OCR](https://github.com/UB-Mannheim/tesseract/wiki) (for OCR features)

## File Structure

```
File-Fusion/
├── main.py                          # Main GUI application
├── modules/
│   ├── image_tools.py              # Image processing functions
│   ├── pdf_organize.py             # PDF organization
│   ├── pdf_convert.py              # PDF conversions
│   ├── pdf_edit.py                 # PDF editing & security
│   └── advanced_tools.py           # OCR & AI features
├── register_context_menu.ps1       # Add to Windows context menu
├── unregister_context_menu.ps1     # Remove from context menu
├── build.ps1                        # Build standalone .exe
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## Usage Tips

### Save Location Dialog
All operations now ask where you want to save the output file or folder. This gives you full control over file organization.

### Context Menu Workflow
1. Download any file (image, PDF, document)
2. Right-click the file
3. Select "Open with File-Fusion"
4. File loads automatically in the appropriate tab
5. Choose your operation and save location

### Batch Processing
- **Image Converter**: Select multiple images and convert all at once
- **PDF Merge**: Select multiple PDFs to merge into one
- **PDF Split**: Split one PDF into multiple pages

## Troubleshooting

**Import Errors**: Make sure virtual environment is activated
```powershell
D:\Pyfile\.venv\Scripts\Activate.ps1
```

**Office Conversions Fail**: Requires Microsoft Office installed

**PDF → Images Fails**: Install Poppler and add to PATH

**OCR Not Working**: Install Tesseract-OCR and add to PATH

**Context Menu Not Appearing**: Run `register_context_menu.ps1` as Administrator

## Version

**Python**: 3.13.7  
**Environment**: D:\Pyfile\.venv  
**Framework**: CustomTkinter (Dark Mode)

---

**Enjoy using File-Fusion!** 🎉
