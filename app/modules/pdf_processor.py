import pymupdf
import os


def convert_pdf_to_images(pdf_path, output_dir):

    os.makedirs(output_dir, exist_ok=True)

    document = pymupdf.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document):

        pix = page.get_pixmap(
            matrix=pymupdf.Matrix(2, 2),
            alpha=False
        )

        image_path = os.path.join(
            output_dir,
            f"page_{page_number + 1}.png"
        )

        pix.save(image_path)

        pages.append({
            "page_number": page_number + 1,
            "image_path": image_path,
            "width": pix.width,
            "height": pix.height
        })

    total_pages = len(document)

    document.close()

    return {
        "total_pages": total_pages,
        "pages": pages
    }