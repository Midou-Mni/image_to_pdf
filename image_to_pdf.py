"""
📄 Image to PDF Converter
- Converts multiple images (PNG, JPG, JPEG, GIF, BMP, TIFF, WebP) to a single PDF.
- Supports GUI selection and command-line batch mode.
- Automatically converts images to RGB and handles errors gracefully.
- Optional A4 resizing (uncomment resize_to_a4 line if needed)
"""

import os
import sys
from PIL import Image
import tkinter as tk
from tkinter import filedialog, messagebox

SUPPORTED_FORMATS = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')

A4_SIZE = (2480, 3508)  

def images_to_pdf(image_files, output_pdf, resize_to_a4=False):
    images = []
    failed_files = []

    image_files.sort(key=lambda x: os.path.basename(x).lower())

    for i, file in enumerate(image_files, 1):
        try:
            if not file.lower().endswith(SUPPORTED_FORMATS):
                print(f"⚠️ Skipping unsupported format: {file}")
                continue
            if not os.path.exists(file):
                print(f"❌ File not found: {file}")
                continue

            with Image.open(file) as img:
                if img.mode in ("RGBA", "P"):
                    img = img.convert("RGB")
                
                if resize_to_a4:
                    img = img.resize(A4_SIZE)

                images.append(img.copy())  # copy ensures the image remains after closing
            print(f"[{i}/{len(image_files)}] Added: {os.path.basename(file)} ({img.size[0]}x{img.size[1]})")
        except Exception as e:
            failed_files.append(file)
            print(f"❌ Failed to process {file}: {str(e)}")

    if not images:
        print("❌ No valid images found to convert.")
        return False

    try:
        images[0].save(output_pdf, save_all=True, append_images=images[1:])
        print(f"\n✅ PDF saved successfully: {output_pdf}")
        print(f"📄 Total pages: {len(images)}")
        if failed_files:
            print("⚠️ Some files were skipped:")
            for f in failed_files:
                print(f"  - {f}")
        return True
    except Exception as e:
        print(f"❌ Error saving PDF: {str(e)}")
        return False

def get_images_gui():
    root = tk.Tk()
    root.withdraw()
    filetypes = [('Image files', '*.png *.jpg *.jpeg *.gif *.bmp *.tiff *.webp')]
    files = filedialog.askopenfilenames(title="Select images to convert", filetypes=filetypes)
    root.destroy()
    return list(files)

def get_output_path_gui(default_name="converted_images.pdf"):
    root = tk.Tk()
    root.withdraw()
    path = filedialog.asksaveasfilename(
        title="Save PDF as",
        defaultextension=".pdf",
        initialfile=default_name,
        filetypes=[('PDF files', '*.pdf')]
    )
    root.destroy()
    return path

def interactive_mode():
    print("🖼️ Image to PDF Converter - GUI Mode")
    image_files = get_images_gui()
    if not image_files:
        print("❌ No images selected. Exiting.")
        return
    print(f"📁 Selected {len(image_files)} images.")

    output_pdf = get_output_path_gui()
    if not output_pdf:
        print("❌ Output path not provided. Exiting.")
        return

    success = images_to_pdf(image_files, output_pdf)
    if success:
        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("Success", f"PDF created successfully!\n\nSaved as:\n{output_pdf}")
        root.destroy()

def command_line_mode():
    print("📝 Image to PDF Converter - CLI Mode")
    image_files = input("Enter image file paths (comma-separated): ").strip().split(',')
    image_files = [f.strip() for f in image_files if f.strip()]
    if not image_files:
        print("❌ No files provided. Exiting.")
        return
    output_pdf = input("Enter output PDF filename (default: output.pdf): ").strip() or "output.pdf"
    if not output_pdf.lower().endswith(".pdf"):
        output_pdf += ".pdf"
    images_to_pdf(image_files, output_pdf)

if __name__ == "__main__":
    try:
        if len(sys.argv) > 1:
            if sys.argv[1] in ('-h', '--help'):
                print("Usage:")
                print("  python image_to_pdf.py           # GUI interactive mode")
                print("  python image_to_pdf.py --cli     # Command-line mode")
                print("  python image_to_pdf.py file1.jpg file2.png ... # Direct conversion")
                sys.exit(0)
            elif sys.argv[1] == '--cli':
                command_line_mode()
            else:
                image_files = sys.argv[1:]
                output_pdf = "converted_images.pdf"
                images_to_pdf(image_files, output_pdf)
        else:
            interactive_mode()
    except KeyboardInterrupt:
        print("\n👋 Conversion cancelled by user.")
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
