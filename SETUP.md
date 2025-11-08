# 🎯 SETUP GUIDE - File-Fusion

## Step 1: Add to Windows Context Menu (Recommended)

This allows you to right-click any file and open it directly in File-Fusion!

1. **Open PowerShell as Administrator**
   - Press `Win + X`
   - Select "Windows PowerShell (Admin)" or "Terminal (Admin)"

2. **Navigate to File-Fusion folder**
   ```powershell
   cd D:\Pyfile\File-Fusion
   ```

3. **Run the registration script**
   ```powershell
   .\register_context_menu.ps1
   ```

4. **Done!** Now right-click any supported file:
   - Images: PNG, JPG, JPEG, WEBP
   - PDFs: PDF
   - Documents: DOCX, PPTX
   
   And select **"Open with File-Fusion"**

## Step 2: Test the Application

```powershell
D:\Pyfile\.venv\Scripts\python.exe main.py
```

Or double-click any supported file and choose "Open with File-Fusion"!

## Step 3: Build Standalone .exe (Optional)

If you want a portable .exe file:

```powershell
cd D:\Pyfile\File-Fusion
.\build.ps1
```

The .exe will be in the `dist` folder. You can:
- Copy it anywhere
- Create desktop shortcuts
- Share it with others (they won't need Python!)

## How to Use

### Example 1: Convert Image Format
1. Right-click a PNG image → "Open with File-Fusion"
2. App opens with image loaded in "Image Utilities" tab
3. Switch to "Image Converter" tab
4. Click "Select Images" (your file is already selected)
5. Choose output format (JPG, PNG, WEBP)
6. Click "Run"
7. **Choose where to save** in the dialog
8. Done! ✅

### Example 2: Compress Large Image
1. Right-click image → "Open with File-Fusion"
2. Already in "Image Utilities" tab
3. Select "Compress" tool
4. Click "Run"
5. **Choose save location** in the dialog
6. Get smaller file size! ✅

### Example 3: Merge Multiple PDFs
1. Run File-Fusion: `D:\Pyfile\.venv\Scripts\python.exe main.py`
2. Go to "PDF Organize" tab
3. Click "Select PDFs"
4. Select multiple PDF files (hold Ctrl)
5. Click "Merge"
6. **Choose save location** for merged PDF
7. Done! ✅

### Example 4: Convert Word to PDF
1. Right-click .docx file → "Open with File-Fusion"
2. Already in "Convert to PDF" tab
3. Click "Word→PDF"
4. **Choose output folder**
5. PDF created! ✅

## Key Features

✅ **All operations ask for save location** - Full control over where files go!  
✅ **Context menu integration** - Right-click any file to open  
✅ **Command-line support** - Can be used in scripts  
✅ **Portable .exe option** - Share with anyone  
✅ **Dark modern UI** - Easy on the eyes  
✅ **Multi-threaded** - UI stays responsive during operations  

## Uninstall Context Menu

If you want to remove the right-click menu entries:

```powershell
cd D:\Pyfile\File-Fusion
.\unregister_context_menu.ps1
```

Run as Administrator.

## Need Help?

Check `README.md` for:
- Full feature list
- Troubleshooting
- External dependencies
- System requirements

---

**You're all set!** 🎉 Start using File-Fusion by right-clicking any supported file!
