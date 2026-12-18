from app.modules.handwriting import HandwritingReader

reader = HandwritingReader()

result = reader.extract_text(
    "uploads/sample/page_1.png"
)

print(result)

