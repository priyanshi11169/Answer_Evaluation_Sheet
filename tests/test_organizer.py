from app.modules.answer_organizer import AnswerOrganizer

organizer = AnswerOrganizer()

pages = [
    {
        "page_number": 1,
        "extracted_text": "Q1. Explain photosynthesis. Photosynthesis is the process..."
    },
    {
        "page_number": 2,
        "extracted_text": "Q1 continued... It converts light energy into chemical energy."
    }
]

result = organizer.organize_answers(pages)

print(result)