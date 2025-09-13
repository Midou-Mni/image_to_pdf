# Image to PDF Converter

A compact, user-friendly Python script that converts one or more images into a single multi-page PDF.

This project supports three ways to run the converter:

- GUI mode (default): pick images using a graphical file picker; the PDF is saved next to the first selected image.
- Command-line interactive mode (`--cli`): type comma-separated paths and a target filename.
- Direct conversion: pass image paths on the command line to convert immediately.

## Quick start

Open PowerShell and change to the project folder:

```powershell
cd "F:\1Programing\languages\python\image to pdf"
```

Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install Pillow
```

Run the script (GUI mode):

```powershell
python image_to_pdf.py
```

Or run the bundled interpreter in the project virtualenv:

```powershell
.\.venv\Scripts\python.exe image_to_pdf.py
```

## Usage

### GUI mode (recommended)
Run without arguments. A file dialog will open; after you select images the script converts them and saves the PDF in the same folder as the first selected image. The default filename is `converted_images.pdf`.

### Command-line interactive mode
Run with `--cli` to enter comma-separated image paths, then type the output filename when prompted:

```powershell
python image_to_pdf.py --cli
```

### Direct conversion
Pass image file paths directly to convert them immediately. Example:

```powershell
python image_to_pdf.py photo1.jpg photo2.png
```

The direct-conversion mode saves the output as `converted_images.pdf` in the current working directory unless you move or rename it.

## Supported image formats

PNG, JPEG (.jpg, .jpeg), GIF, BMP, TIFF, WebP (file extensions are matched case-insensitively).

## Output filename & location

- GUI mode: Saved in the directory that contains the first selected image. Default filename: `converted_images.pdf`.
- If a file with that name already exists, the script automatically picks `converted_images_1.pdf`, `converted_images_2.pdf`, etc.
- CLI interactive mode: use the name you enter.
- Direct conversion: `converted_images.pdf` in the current working directory.

## Example

1. Start the script:

```powershell
python image_to_pdf.py
```

2. Select `001.jpg`, `002.jpg` in the file picker.
3. The script will save `converted_images.pdf` next to `001.jpg` (or `converted_images_1.pdf` if a file exists).

## Troubleshooting

- Error: `bad option "-initialvalue"` — older tkinter versions may reject the `initialvalue` option. The script uses `initialfile` instead, which is widely supported.
- GUI dialogs won't open — ensure you run Python in a desktop session (not headless) on Windows.
- Pillow fails to open an image — confirm the file is not corrupted and that the extension corresponds to a supported format.
- PowerShell parsing: if passing multiple filenames directly on the command line, wrap paths with spaces in quotes. Example:

```powershell
python image_to_pdf.py "C:\Users\Me\Pictures\photo 1.jpg" "C:\Users\Me\Pictures\photo 2.png"
```

## Files you may add

- `requirements.txt` — if you want a pinned dependency file, create one containing `Pillow`.

## License

MIT — free to use, modify, and distribute.

---

If you want any of the following, say which and I will add it:

- `requirements.txt` (simple)
- A command-line flag to force a "save as" dialog instead of auto-saving next to the images
- An automated test or example images folder to demonstrate the conversion