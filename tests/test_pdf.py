from app.modules.pdf_processor import convert_pdf_to_images

result = convert_pdf_to_images(
    pdf_path="uploads/Science.pdf",
    output_dir="uploads/sample"
)

print(result)