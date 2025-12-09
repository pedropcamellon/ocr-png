# ocr-png

A Python tool to extract text from PNG images using Tesseract OCR. Built to process Duolingo lesson screenshots and extract the text content.

## Features

- Batch process all PNG files in a directory
- Clean OCR output by removing common artifacts (®, @, ©, ™, etc.)
- Save extracted text to a single output file

## Requirements

- Python 3.13+
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed on your system
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

1. Install Tesseract OCR for Windows from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)

2. Clone this repository and install dependencies:

   ```bash
   uv sync
   ```

3. Update the Tesseract path in `main.py` if needed:

   ```python
   pytesseract.pytesseract.tesseract_cmd = r"C:\path\to\tesseract.exe"
   ```

## Usage

1. Place PNG images in the `data/` folder

2. Run the script:

   ```bash
   uv run python main.py
   ```

3. Find extracted text in `extracted_text.txt`

## Output Format

```text
============================================================
File: IMG_001.PNG
============================================================
<extracted text here>

============================================================
File: IMG_002.PNG
============================================================
<extracted text here>
```

## Dependencies

- `pytesseract` - Python wrapper for Tesseract OCR
- `pillow` - Image processing library
