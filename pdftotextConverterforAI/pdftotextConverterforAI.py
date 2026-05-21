from pathlib import Path
from pypdf import PdfReader


def convert_pdf_to_txt(pdf_path: str) -> bool:
    """
    Convert a PDF file to a text file in the same folder.
    """
    try:
        pdf_file = Path(pdf_path).expanduser()

        if not pdf_file.exists():
            print(f"Error: File not found: {pdf_file}")
            return False

        if not pdf_file.is_file() or pdf_file.suffix.lower() != ".pdf":
            print(f"Error: Not a PDF file: {pdf_file}")
            return False

        print(f"Reading PDF: {pdf_file}")
        reader = PdfReader(str(pdf_file))

        chunks = []
        for page_num, page in enumerate(reader.pages, start=1):
            chunks.append(f"\n--- Page {page_num} ---\n")
            chunks.append(page.extract_text() or "")

        text_content = "".join(chunks)

        output_path = pdf_file.with_suffix(".txt")
        print(f"Writing to: {output_path}")
        output_path.write_text(text_content, encoding="utf-8")

        print(f"Conversion successful: {output_path}")
        return True

    except Exception as e:
        print(f"Error during conversion: {e}")
        return False


def main() -> None:
    print("=" * 60)
    print("PDF to Text Converter for AI")
    print("=" * 60)

    pdf_path = input("\nPlease enter the PDF file path: ").strip().strip('"').strip("'")
    if not pdf_path:
        print("Error: No path provided.")
        return

    convert_pdf_to_txt(pdf_path)


if __name__ == "__main__":
    main()
