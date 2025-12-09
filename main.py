import re

import pytesseract
from PIL import Image
from pathlib import Path

# Configure Tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Users\725536\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"
)


def clean_text(text: str) -> str:
    """Remove OCR artifacts and weird symbols."""
    # Remove common OCR noise symbols
    text = re.sub(r"[®©™@°•·¢£¥€¤]", "", text)
    # Remove other non-standard characters but keep basic punctuation
    text = re.sub(r"[^\w\s.,!?;:'\"-]", "", text)
    # Clean up multiple spaces
    text = re.sub(r" +", " ", text)
    # Clean up multiple newlines
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_text_from_image(image_path: Path) -> str:
    """Extract text from a single image using Tesseract OCR."""
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return clean_text(text)


def process_all_images(data_dir: Path) -> dict[str, str]:
    """Process all PNG images in the data directory."""
    results = {}

    # Use case-insensitive matching by checking both extensions
    png_files = sorted(set(data_dir.glob("*.PNG")) | set(data_dir.glob("*.png")))

    for image_path in png_files:
        print(f"Processing: {image_path.name}")
        try:
            text = extract_text_from_image(image_path)
            results[image_path.name] = text
            print(f"  Extracted {len(text)} characters")
        except Exception as e:
            print(f"  Error: {e}")
            results[image_path.name] = f"ERROR: {e}"

    return results


def main():
    data_dir = Path(__file__).parent / "data"

    if not data_dir.exists():
        print(f"Data directory not found: {data_dir}")
        return

    print(f"Scanning for PNG files in: {data_dir}")
    results = process_all_images(data_dir)

    # Save results to output file
    output_file = Path(__file__).parent / "extracted_text.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        for filename, text in results.items():
            f.write(f"{'=' * 60}\n")
            f.write(f"File: {filename}\n")
            f.write(f"{'=' * 60}\n")
            f.write(text)
            f.write("\n\n")

    print(f"\nExtracted text saved to: {output_file}")
    print(f"Processed {len(results)} images")


if __name__ == "__main__":
    main()
