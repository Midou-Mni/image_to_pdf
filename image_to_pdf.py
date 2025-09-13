from PIL import Image
import os
import sys
from tkinter import filedialog, messagebox
import tkinter as tk

def images_to_pdf(image_files, output_pdf):
    """
    Convert a list of image files to a single PDF
    
    Args:
        image_files (list): List of image file paths
        output_pdf (str): Output PDF file path
    """
    images = []
    supported_formats = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')

    for file in image_files:
        try:
            if not file.lower().endswith(supported_formats):
                print(f"Skipping unsupported file format: {file}")
                continue
                
            if not os.path.exists(file):
                print(f"File not found: {file}")
                continue
                
            img = Image.open(file)
            print(f"Processing: {os.path.basename(file)} ({img.size[0]}x{img.size[1]})")

            # Convert all images to RGB (PDFs don't support alpha channel)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")

            images.append(img)
            
        except Exception as e:
            print(f"Error processing {file}: {str(e)}")
            continue

    if images:
        try:
            # Save all images into a single PDF
            images[0].save(output_pdf, save_all=True, append_images=images[1:])
            print(f"\n✅ PDF saved successfully as: {output_pdf}")
            print(f"📄 Total pages: {len(images)}")
            return True
        except Exception as e:
            print(f"❌ Error saving PDF: {str(e)}")
            return False
    else:
        print("❌ No valid images found to convert.")
        return False

def get_images_gui():
    """Use GUI to select image files"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    filetypes = [
        ('Image files', '*.png *.jpg *.jpeg *.gif *.bmp *.tiff *.webp'),
        ('PNG files', '*.png'),
        ('JPEG files', '*.jpg *.jpeg'),
        ('All files', '*.*')
    ]
    
    image_files = filedialog.askopenfilenames(
        title="Select image files to convert to PDF",
        filetypes=filetypes
    )
    
    root.destroy()
    return list(image_files)

def get_output_path_gui(default_name="converted_images.pdf"):
    """Use GUI to select output PDF path"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    output_path = filedialog.asksaveasfilename(
        title="Save PDF as",
        defaultextension=".pdf",
        filetypes=[('PDF files', '*.pdf'), ('All files', '*.*')],
        initialfile=default_name
    )
    
    root.destroy()
    return output_path

def interactive_mode():
    """Interactive mode for selecting files and output location"""
    print("🖼️  Image to PDF Converter")
    print("=" * 40)
    
    # Get image files
    print("Select image files to convert...")
    image_files = get_images_gui()
    
    if not image_files:
        print("❌ No images selected. Exiting.")
        return
    
    print(f"\n📁 Selected {len(image_files)} file(s):")
    for i, file in enumerate(image_files, 1):
        print(f"  {i}. {os.path.basename(file)}")
    
    # Automatically set output path in the same directory as first image
    first_image_dir = os.path.dirname(image_files[0])
    default_name = "converted_images.pdf"
    output_pdf = os.path.join(first_image_dir, default_name)
    
    counter = 1
    base_name = "converted_images"
    while os.path.exists(output_pdf):
        output_pdf = os.path.join(first_image_dir, f"{base_name}_{counter}.pdf")
        counter += 1
    
    print(f"\n💾 PDF will be saved as: {output_pdf}")
    
    print(f"\n🔄 Converting images to PDF...")
    success = images_to_pdf(image_files, output_pdf)
    
    if success:
        root = tk.Tk()
        root.withdraw()
        messagebox.showinfo("Success", f"PDF created successfully!\n\nSaved as:\n{output_pdf}")
        root.destroy()

def command_line_mode():
    """Command line mode for batch processing"""
    print("📝 Command Line Mode")
    print("Usage: Enter image file paths (separated by commas) and output PDF name")
    print("Example: image1.jpg,image2.png,image3.jpeg")
    print()
    
    # Get image files from user input
    while True:
        file_input = input("Enter image file paths (comma-separated) or 'q' to quit: ").strip()
        
        if file_input.lower() == 'q':
            return
            
        if not file_input:
            print("Please enter at least one image file path.")
            continue
            
        image_files = [f.strip() for f in file_input.split(',')]
        break
    
    # Get output PDF name
    output_pdf = input("Enter output PDF name (default: output.pdf): ").strip()
    if not output_pdf:
        output_pdf = "output.pdf"
    
    if not output_pdf.endswith('.pdf'):
        output_pdf += '.pdf'
    
    # Convert images to PDF
    print(f"\n🔄 Converting images to PDF...")
    images_to_pdf(image_files, output_pdf)

if __name__ == "__main__":
    try:
        print("🖼️  Image to PDF Converter")
        print("=" * 40)
        
        if len(sys.argv) > 1:
            # Command line arguments provided
            if sys.argv[1] == '--help' or sys.argv[1] == '-h':
                print("Usage:")
                print("  python image_to_pdf.py                    # Interactive GUI mode")
                print("  python image_to_pdf.py --cli              # Command line mode")
                print("  python image_to_pdf.py image1.jpg [...]   # Direct conversion")
                print()
                print("Supported formats: PNG, JPEG, GIF, BMP, TIFF, WebP")
                sys.exit(0)
            elif sys.argv[1] == '--cli':
                command_line_mode()
            else:
                # Direct file conversion from command line
                image_files = sys.argv[1:]
                output_pdf = "converted_images.pdf"
                print(f"Converting {len(image_files)} image(s) to {output_pdf}...")
                images_to_pdf(image_files, output_pdf)
        else:
            # Interactive GUI mode (default)
            interactive_mode()
            
    except KeyboardInterrupt:
        print("\n\n👋 Conversion cancelled by user.")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {str(e)}")
        print("Please check your files and try again.")
