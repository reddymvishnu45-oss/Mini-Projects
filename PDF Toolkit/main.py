
import pymupdf
import traceback
from pathlib import Path


def get_pdf_path():

    path = Path(
        input("Enter PDF path: ").strip().strip('"')
    )

    if not path.is_file():
        raise FileNotFoundError("PDF file does not exist.")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Please select a PDF file.")

    return path


def get_output_path():

    path = Path(
        input("Enter output PDF path: ").strip().strip('"')
    )

    if path.suffix.lower() != ".pdf":
        path = path.with_suffix(".pdf")

    if path.exists():
        raise FileExistsError("Output file already exists.")

    return path


def merge_pdfs():

    count = int(input("Number of PDF files: "))

    if count < 2:
        raise ValueError("Select at least two PDF files.")

    with pymupdf.open() as merged:

        for i in range(count):

            print(f"\nPDF {i + 1}")

            path = get_pdf_path()

            with pymupdf.open(path) as document:
                merged.insert_pdf(document)

        output = get_output_path()

        merged.save(output)

    print(f"[SUCCESS] Merged PDF saved: {output}")


def split_pdf():

    path = get_pdf_path()

    folder = path.parent / f"{path.stem}_split"

    folder.mkdir(exist_ok=False)

    with pymupdf.open(path) as document:

        for i in range(len(document)):

            with pymupdf.open() as page_pdf:

                page_pdf.insert_pdf(
                    document,
                    from_page=i,
                    to_page=i
                )

                output = folder / f"page_{i + 1}.pdf"

                page_pdf.save(output)

                print(f"[SUCCESS] {output.name}")

    print(f"Output folder: {folder}")


def extract_text():

    path = get_pdf_path()

    output = path.with_name(
        f"{path.stem}_extracted.txt"
    )

    with pymupdf.open(path) as document:

        with output.open("x", encoding="utf-8") as file:

            for i, page in enumerate(document):

                file.write(f"\n--- Page {i + 1} ---\n")
                file.write(page.get_text())

    print(f"[SUCCESS] Text saved: {output}")


def extract_pages():

    path = get_pdf_path()

    with pymupdf.open(path) as document:

        print(f"Total pages: {len(document)}")

        start = int(input("Start page: "))
        end = int(input("End page: "))

        if not 1 <= start <= end <= len(document):

            raise ValueError("Invalid page range.")

        output = get_output_path()

        with pymupdf.open() as extracted:

            extracted.insert_pdf(
                document,
                from_page=start - 1,
                to_page=end - 1
            )

            extracted.save(output)

    print(f"[SUCCESS] PDF saved: {output}")


def pdf_information():

    path = get_pdf_path()

    with pymupdf.open(path) as document:

        metadata = document.metadata or {}

        print("\n" + "=" * 45)
        print("              PDF INFORMATION")
        print("=" * 45)

        print(f"Filename : {path.name}")
        print(f"Pages    : {len(document)}")
        print(f"Size     : {path.stat().st_size / 1024:.2f} KB")
        print(f"Title    : {metadata.get('title') or 'Unknown'}")
        print(f"Author   : {metadata.get('author') or 'Unknown'}")
        print(f"Creator  : {metadata.get('creator') or 'Unknown'}")

        print("=" * 45)


def rotate_pdf():

    path = get_pdf_path()

    angle = int(
        input("Rotation angle (90, 180, 270): ")
    )

    if angle not in [90, 180, 270]:

        raise ValueError("Invalid rotation angle.")

    output = get_output_path()

    with pymupdf.open(path) as document:

        for page in document:

            page.set_rotation(
                (page.rotation + angle) % 360
            )

        document.save(output)

    print(f"[SUCCESS] Rotated PDF saved: {output}")


def pdf_to_images():

    path = get_pdf_path()

    folder = path.parent / f"{path.stem}_images"

    folder.mkdir(exist_ok=False)

    with pymupdf.open(path) as document:

        for i, page in enumerate(document):

            image = page.get_pixmap(dpi=150)

            output = folder / f"page_{i + 1}.png"

            image.save(output)

            print(f"[SUCCESS] {output.name}")

    print(f"Images saved in: {folder}")


def display_menu():

    print("\n" + "=" * 45)
    print("                PDF TOOLKIT")
    print("=" * 45)

    print("1. Merge PDFs")
    print("2. Split PDF")
    print("3. Extract Text")
    print("4. Extract Pages")
    print("5. PDF Information")
    print("6. Rotate PDF")
    print("7. PDF to Images")
    print("8. Exit")

    print("=" * 45)


def main():

    operations = {
        "1": merge_pdfs,
        "2": split_pdf,
        "3": extract_text,
        "4": extract_pages,
        "5": pdf_information,
        "6": rotate_pdf,
        "7": pdf_to_images
    }

    try:

        while True:

            display_menu()

            choice = input("Enter choice: ").strip()

            if choice == "8":

                print("Thank you for using PDF Toolkit.")
                break

            try:

                if choice not in operations:

                    raise ValueError("Invalid menu choice.")

                operations[choice]()

            except ValueError as e:

                print(f"[INVALID INPUT] {e}")

            except FileNotFoundError as e:

                print(f"[FILE NOT FOUND] {e}")

            except FileExistsError as e:

                print(f"[FILE EXISTS] {e}")

            except PermissionError as e:

                print(f"[PERMISSION ERROR] {e}")

            except Exception as e:

                print(f"[{type(e).__name__}] {e}")
                traceback.print_exc()

    except KeyboardInterrupt:

        print("\n[CANCELLED] Operation stopped by user.")

    except Exception as e:

        print(f"[ERROR] {e}")
        traceback.print_exc()

    finally:

        print("\nProgram terminated.")


if __name__ == "__main__":
    main()
7