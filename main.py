"""
File-Fusion main GUI
Creates tabs and wires to modules in modules/
"""
import customtkinter as ctk
from tkinter import filedialog, messagebox
import threading
import os
import sys

# Import modules
from modules import image_tools, pdf_organize, pdf_convert, pdf_edit, advanced_tools

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('blue')


class FileFusionApp(ctk.CTk):
    def __init__(self, initial_file=None):
        super().__init__()
        self.title('File-Fusion')
        self.geometry('1000x700')
        self.resizable(True, True)
        self.initial_file = initial_file
        self.create_ui()
        
        # If a file was passed via command line, load it
        if self.initial_file and os.path.exists(self.initial_file):
            self.load_initial_file()

    def create_ui(self):
        title = ctk.CTkLabel(self, text='File-Fusion', font=ctk.CTkFont(size=28, weight='bold'))
        title.pack(pady=12)
        self.tabview = ctk.CTkTabview(self, width=940, height=540)
        self.tabview.pack(padx=20, pady=6)
        # Add required tabs
        tabs = ['Image Converter', 'Image Utilities', 'PDF Organize', 'Convert to PDF', 'Convert from PDF', 'PDF Edit & Secure', 'Advanced Tools']
        for t in tabs:
            self.tabview.add(t)
        # Create UI per tab
        self.setup_image_converter_tab()
        self.setup_image_utils_tab()
        self.setup_pdf_organize_tab()
        self.setup_convert_to_pdf_tab()
        self.setup_convert_from_pdf_tab()
        self.setup_pdf_edit_tab()
        self.setup_advanced_tab()

        # Status box
        self.status = ctk.CTkTextbox(self, width=940, height=70)
        self.status.pack(pady=8)
        self.log('Ready')

    def log(self, message: str):
        self.status.insert('end', message + '\n')
        self.status.see('end')
        self.update()

    def load_initial_file(self):
        """Load file passed via command line and select appropriate tab"""
        ext = os.path.splitext(self.initial_file)[1].lower()
        filename = os.path.basename(self.initial_file)
        
        if ext in ['.png', '.jpg', '.jpeg', '.webp']:
            # Load as image
            self.img_single = self.initial_file
            self.tabview.set('Image Utilities')
            self.log(f'Loaded: {filename}')
        elif ext == '.pdf':
            # Load as PDF for editing
            self.edit_pdf = self.initial_file
            self.tabview.set('PDF Edit & Secure')
            self.log(f'Loaded PDF: {filename}')
        elif ext in ['.docx', '.pptx']:
            # Load for conversion
            self.convert_file = self.initial_file
            self.tabview.set('Convert to PDF')
            self.log(f'Loaded Office file: {filename}')
        else:
            self.log(f'Loaded file: {filename} (please select appropriate tab)')

    # ---- Image Converter Tab ----
    def setup_image_converter_tab(self):
        tab = self.tabview.tab('Image Converter')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        self.img_files = []
        select_btn = ctk.CTkButton(frame, text='Select Images', command=self.select_images)
        select_btn.grid(row=0, column=0, padx=10, pady=10)
        self.format_combo = ctk.CTkComboBox(frame, values=['PNG', 'JPG', 'WEBP'])
        self.format_combo.set('PNG')
        self.format_combo.grid(row=0, column=1, padx=10, pady=10)
        run_btn = ctk.CTkButton(frame, text='Run', command=self.run_image_convert)
        run_btn.grid(row=0, column=2, padx=10, pady=10)

    def select_images(self):
        paths = filedialog.askopenfilenames(title='Select images', filetypes=[('Images', '*.png *.jpg *.jpeg *.webp'), ('All', '*.*')])
        if paths:
            self.img_files = list(paths)
            self.log(f'Selected {len(self.img_files)} images')

    def run_image_convert(self):
        if not self.img_files:
            messagebox.showerror('Error', 'Select images first')
            return
        
        # Ask for output folder
        out_folder = filedialog.askdirectory(title='Select output folder')
        if not out_folder:
            return
            
        out_fmt = self.format_combo.get().upper()
        def task():
            try:
                for p in self.img_files:
                    base = os.path.basename(os.path.splitext(p)[0])
                    ext = 'jpg' if out_fmt == 'JPG' else out_fmt.lower()
                    out_path = os.path.join(out_folder, f"{base}_converted.{ext}")
                    counter = 1
                    while os.path.exists(out_path):
                        out_path = os.path.join(out_folder, f"{base}_converted_{counter}.{ext}")
                        counter += 1
                    out = image_tools.convert_image(p, out_path, out_fmt)
                    self.log(f'Converted: {out}')
                self.log('Image conversion complete')
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    # ---- Image Utilities Tab ----
    def setup_image_utils_tab(self):
        tab = self.tabview.tab('Image Utilities')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        # segmented button for tool selection
        self.img_tool = ctk.CTkSegmentedButton(frame, values=['Compress','Resize','Crop','Rotate','Watermark'], command=self.on_img_tool_change)
        self.img_tool.grid(row=0, column=0, padx=10, pady=10)
        self.img_tool.set('Compress')
        self.img_utils_select = ctk.CTkButton(frame, text='Select Image', command=self.select_single_image)
        self.img_utils_select.grid(row=0, column=1, padx=10, pady=10)
        self.img_utils_run = ctk.CTkButton(frame, text='Run', command=self.run_img_utility)
        self.img_utils_run.grid(row=0, column=2, padx=10, pady=10)
        self.img_single = None

    def on_img_tool_change(self, val):
        self.log('Tool: ' + str(val))

    def select_single_image(self):
        file = filedialog.askopenfilename(title='Select image', filetypes=[('Images','*.png *.jpg *.jpeg *.webp')])
        if file:
            self.img_single = file
            self.log('Selected: ' + os.path.basename(file))

    def run_img_utility(self):
        if not self.img_single:
            messagebox.showerror('Error', 'Select an image first')
            return
        tool = self.img_tool.get()
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.img_single)[0])
        default_name = f"{base_name}_{tool.lower()}.jpg"
        out_path = filedialog.asksaveasfilename(
            title=f'Save {tool} output',
            defaultextension='.jpg',
            initialfile=default_name,
            filetypes=[('JPEG', '*.jpg'), ('PNG', '*.png'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                if tool == 'Compress':
                    out = image_tools.compress_image(self.img_single, out_path, quality=85)
                elif tool == 'Resize':
                    out = image_tools.resize_image(self.img_single, out_path, width=800, height=600)
                elif tool == 'Crop':
                    out = image_tools.crop_image(self.img_single, out_path, box=(0, 0, 400, 400))
                elif tool == 'Rotate':
                    out = image_tools.rotate_image(self.img_single, out_path, angle=90)
                elif tool == 'Watermark':
                    out = image_tools.watermark_image(self.img_single, out_path, text='File-Fusion')
                else:
                    raise Exception('Unknown tool')
                self.log(f'{tool} output: {out}')
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    # ---- PDF Organize Tab ----
    def setup_pdf_organize_tab(self):
        tab = self.tabview.tab('PDF Organize')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        self.pdf_files = []
        select_btn = ctk.CTkButton(frame, text='Select PDFs', command=self.select_pdfs)
        select_btn.grid(row=0, column=0, padx=10, pady=10)
        merge_btn = ctk.CTkButton(frame, text='Merge', command=self.run_merge_pdfs)
        merge_btn.grid(row=0, column=1, padx=10, pady=10)
        split_btn = ctk.CTkButton(frame, text='Split (1-1,2-2)', command=self.run_split_dummy)
        split_btn.grid(row=0, column=2, padx=10, pady=10)

    def select_pdfs(self):
        paths = filedialog.askopenfilenames(title='Select PDFs', filetypes=[('PDF','*.pdf')])
        if paths:
            self.pdf_files = list(paths)
            self.log(f'Selected {len(self.pdf_files)} PDFs')

    def run_merge_pdfs(self):
        if not self.pdf_files:
            messagebox.showerror('Error','Select PDFs first')
            return
        
        # Ask for save location
        out_path = filedialog.asksaveasfilename(
            title='Save merged PDF',
            defaultextension='.pdf',
            initialfile='merged.pdf',
            filetypes=[('PDF', '*.pdf'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                out = pdf_organize.merge_pdfs(self.pdf_files, out_path)
                self.log('Merged: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_split_dummy(self):
        # demo split: split first pdf into individual pages
        if not self.pdf_files:
            messagebox.showerror('Error','Select a PDF first')
            return
        
        # Ask for output folder
        out_dir = filedialog.askdirectory(title='Select output folder for split pages')
        if not out_dir:
            return
            
        def task():
            try:
                outs = pdf_organize.split_pdf(self.pdf_files[0], out_dir)
                for p in outs:
                    self.log('Created: ' + p)
                self.log('Split complete')
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    # ---- Convert to PDF Tab ----
    def setup_convert_to_pdf_tab(self):
        tab = self.tabview.tab('Convert to PDF')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        self.convert_file = None
        sel = ctk.CTkButton(frame,text='Select File', command=self.select_convert_file)
        sel.grid(row=0, column=0, padx=10, pady=10)
        word_btn = ctk.CTkButton(frame, text='Word→PDF', command=self.run_word_to_pdf)
        word_btn.grid(row=0, column=1, padx=10, pady=10)
        ppt_btn = ctk.CTkButton(frame, text='PPT→PDF', command=self.run_ppt_to_pdf)
        ppt_btn.grid(row=0, column=2, padx=10, pady=10)
        img_btn = ctk.CTkButton(frame, text='Image→PDF', command=self.run_image_to_pdf)
        img_btn.grid(row=0, column=3, padx=10, pady=10)

    def select_convert_file(self):
        f = filedialog.askopenfilename(title='Select file', filetypes=[('All','*.*')])
        if f:
            self.convert_file = f
            self.log('Selected: ' + os.path.basename(f))

    def run_word_to_pdf(self):
        if not self.convert_file or not self.convert_file.lower().endswith('.docx'):
            messagebox.showerror('Error','Select a .docx file')
            return
        
        # Ask for output folder
        out_dir = filedialog.askdirectory(title='Select output folder')
        if not out_dir:
            return
            
        def task():
            try:
                out = pdf_convert.word_to_pdf(self.convert_file, out_dir)
                self.log('Word->PDF: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_ppt_to_pdf(self):
        if not self.convert_file or not self.convert_file.lower().endswith('.pptx'):
            messagebox.showerror('Error','Select a .pptx file')
            return
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.convert_file)[0])
        out_path = filedialog.asksaveasfilename(
            title='Save PDF',
            defaultextension='.pdf',
            initialfile=f'{base_name}.pdf',
            filetypes=[('PDF', '*.pdf'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                out = pdf_convert.ppt_to_pdf(self.convert_file, out_path)
                self.log('PPT->PDF: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_image_to_pdf(self):
        if not self.convert_file or not any(self.convert_file.lower().endswith(ext) for ext in ('.png','.jpg','.jpeg','.webp')):
            messagebox.showerror('Error','Select an image file')
            return
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.convert_file)[0])
        out_path = filedialog.asksaveasfilename(
            title='Save PDF',
            defaultextension='.pdf',
            initialfile=f'{base_name}.pdf',
            filetypes=[('PDF', '*.pdf'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                out = pdf_convert.images_to_pdf([self.convert_file], out_path)
                self.log('Image->PDF: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    # ---- Convert from PDF Tab ----
    def setup_convert_from_pdf_tab(self):
        tab = self.tabview.tab('Convert from PDF')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        self.cf_pdf = None
        sel = ctk.CTkButton(frame, text='Select PDF', command=self.select_cf_pdf)
        sel.grid(row=0, column=0, padx=10, pady=10)
        pdf2img = ctk.CTkButton(frame, text='PDF→Images', command=self.run_pdf_to_images)
        pdf2img.grid(row=0, column=1, padx=10, pady=10)
        pdf2word = ctk.CTkButton(frame, text='PDF→Word', command=self.run_pdf_to_word)
        pdf2word.grid(row=0, column=2, padx=10, pady=10)

    def select_cf_pdf(self):
        f = filedialog.askopenfilename(title='Select PDF', filetypes=[('PDF','*.pdf')])
        if f:
            self.cf_pdf = f
            self.log('Selected: ' + os.path.basename(f))

    def run_pdf_to_images(self):
        if not self.cf_pdf:
            messagebox.showerror('Error','Select a PDF')
            return
        
        # Ask for output folder
        out_dir = filedialog.askdirectory(title='Select output folder for images')
        if not out_dir:
            return
            
        def task():
            try:
                outs = pdf_convert.pdf_to_images(self.cf_pdf, out_dir)
                for o in outs:
                    self.log('Created: ' + o)
                self.log('PDF to images complete')
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_pdf_to_word(self):
        if not self.cf_pdf:
            messagebox.showerror('Error','Select a PDF')
            return
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.cf_pdf)[0])
        out_path = filedialog.asksaveasfilename(
            title='Save Word document',
            defaultextension='.docx',
            initialfile=f'{base_name}.docx',
            filetypes=[('Word', '*.docx'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                out = pdf_convert.pdf_to_word(self.cf_pdf, out_path)
                self.log('PDF->Word: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    # ---- PDF Edit Tab ----
    def setup_pdf_edit_tab(self):
        tab = self.tabview.tab('PDF Edit & Secure')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        self.edit_pdf = None
        sel = ctk.CTkButton(frame, text='Select PDF', command=self.select_edit_pdf)
        sel.grid(row=0, column=0, padx=10, pady=10)
        wmk = ctk.CTkButton(frame, text='Add Watermark', command=self.run_add_watermark)
        wmk.grid(row=0, column=1, padx=10, pady=10)
        pnum = ctk.CTkButton(frame, text='Add Page Numbers', command=self.run_add_pagenums)
        pnum.grid(row=0, column=2, padx=10, pady=10)
        prot = ctk.CTkButton(frame, text='Protect', command=self.run_protect_pdf)
        prot.grid(row=0, column=3, padx=10, pady=10)

    def select_edit_pdf(self):
        f = filedialog.askopenfilename(title='Select PDF', filetypes=[('PDF','*.pdf')])
        if f:
            self.edit_pdf = f
            self.log('Selected: ' + os.path.basename(f))

    def run_add_watermark(self):
        if not self.edit_pdf:
            messagebox.showerror('Error','Select PDF first')
            return
        def task():
            try:
                # For watermark, we need a watermark PDF
                # For now, show error asking user to provide watermark PDF
                messagebox.showinfo('Info', 'Watermark feature requires a watermark PDF file. This is a placeholder.')
                # In real implementation, you'd prompt for watermark PDF file
                # watermark_path = filedialog.askopenfilename(...)
                # base = os.path.splitext(self.edit_pdf)[0]
                # out_path = f"{base}_watermarked.pdf"
                # out = pdf_edit.watermark_pdf(self.edit_pdf, watermark_path, out_path)
                # self.log('Watermarked: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_add_pagenums(self):
        if not self.edit_pdf:
            messagebox.showerror('Error','Select PDF first')
            return
        def task():
            try:
                # Page numbers not in simplified API - showing placeholder
                messagebox.showinfo('Info', 'Page numbers feature requires reportlab overlay. This is a placeholder.')
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_protect_pdf(self):
        if not self.edit_pdf:
            messagebox.showerror('Error','Select PDF first')
            return
        
        # Ask for password
        from tkinter import simpledialog
        password = simpledialog.askstring('Password', 'Enter password for PDF:', show='*')
        if not password:
            return
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.edit_pdf)[0])
        out_path = filedialog.asksaveasfilename(
            title='Save protected PDF',
            defaultextension='.pdf',
            initialfile=f'{base_name}_protected.pdf',
            filetypes=[('PDF', '*.pdf'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                out = pdf_edit.protect_pdf(self.edit_pdf, out_path, password=password)
                self.log('Protected: ' + out)
                messagebox.showinfo('Success', f'PDF protected with your password')
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    # ---- Advanced Tools Tab ----
    def setup_advanced_tab(self):
        tab = self.tabview.tab('Advanced Tools')
        frame = ctk.CTkFrame(tab)
        frame.pack(padx=10, pady=10, fill='both', expand=True)
        self.adv_file = None
        sel = ctk.CTkButton(frame, text='Select File', command=self.select_adv_file)
        sel.grid(row=0, column=0, padx=10, pady=10)
        ocr_btn = ctk.CTkButton(frame, text='OCR -> TXT', command=self.run_ocr)
        ocr_btn.grid(row=0, column=1, padx=10, pady=10)
        rembg_btn = ctk.CTkButton(frame, text='Remove BG', command=self.run_rembg)
        rembg_btn.grid(row=0, column=2, padx=10, pady=10)

    def select_adv_file(self):
        f = filedialog.askopenfilename(title='Select file', filetypes=[('All','*.*')])
        if f:
            self.adv_file = f
            self.log('Selected: ' + os.path.basename(f))

    def run_ocr(self):
        if not self.adv_file:
            messagebox.showerror('Error','Select PDF first')
            return
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.adv_file)[0])
        out_path = filedialog.asksaveasfilename(
            title='Save OCR PDF',
            defaultextension='.pdf',
            initialfile=f'{base_name}_ocr.pdf',
            filetypes=[('PDF', '*.pdf'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                self.log('Running OCR... this may take a while')
                out = advanced_tools.ocr_pdf(self.adv_file, out_path)
                self.log('OCR output: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()

    def run_rembg(self):
        if not self.adv_file:
            messagebox.showerror('Error','Select an image first')
            return
        
        # Ask for save location
        base_name = os.path.basename(os.path.splitext(self.adv_file)[0])
        out_path = filedialog.asksaveasfilename(
            title='Save image without background',
            defaultextension='.png',
            initialfile=f'{base_name}_nobg.png',
            filetypes=[('PNG', '*.png'), ('All files', '*.*')]
        )
        if not out_path:
            return
            
        def task():
            try:
                self.log('Removing background... this may take a while')
                out = advanced_tools.remove_bg(self.adv_file, out_path)
                self.log('Background removed: ' + out)
            except Exception as e:
                self.log('Error: ' + str(e))
                messagebox.showerror('Error', str(e))
        threading.Thread(target=task, daemon=True).start()


if __name__ == '__main__':
    # Check if file was passed as argument
    initial_file = sys.argv[1] if len(sys.argv) > 1 else None
    app = FileFusionApp(initial_file)
    app.mainloop()
