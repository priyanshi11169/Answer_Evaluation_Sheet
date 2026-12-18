import json

from app.modules.pdf_processor import convert_pdf_to_images
from app.modules.handwriting import HandwritingReader
from app.modules.answer_organizer import AnswerOrganizer
from app.modules.answer_evaluator import AnswerEvaluator


def parse_json(text):
    text = text.strip()
    text = text.replace("```json", "").replace("```", "")
    return json.loads(text)


def main():

    # Step 1: Convert PDF into images
    pdf_result = convert_pdf_to_images(
        "uploads/Science.pdf",
        "uploads/sample"
    )

    print("PDF converted successfully")

    # Step 2: Extract handwriting
    reader = HandwritingReader()
    pages = []

    for page in pdf_result["pages"]:

        text = reader.extract_text(page["image_path"])

        pages.append({
            "page_number": page["page_number"],
            "extracted_text": text
        })

    print("Handwriting extraction completed")

    # Step 3: Organize answers
    organizer = AnswerOrganizer()

    organized_answers = organizer.organize_answers(pages)
    organized_answers = parse_json(organized_answers)

    print("\nOrganized Answers:")
    print(json.dumps(organized_answers, indent=4))

    # Step 4: Load answer key
    with open("uploads/answer_key.json", "r") as file:
        answer_key = json.load(file)

    # Step 5: Evaluate answers
    evaluator = AnswerEvaluator()
    results = []

    for question in organized_answers["questions"]:

        question_number = question["question_number"]
        student_answer = question["text"]

        if question_number in answer_key:

            reference = answer_key[question_number]

            evaluation = evaluator.evaluate_answer(
                student_answer,
                reference["reference_answer"],
                reference["max_marks"]
            )

            evaluation = parse_json(evaluation)

            review_status = evaluator.check_confidence(
                evaluation["confidence"]
            )

            results.append({
                "question_number": question_number,
                "student_answer": student_answer,
                "marks_awarded": evaluation["marks_awarded"],
                "max_marks": evaluation["max_marks"],
                "reason": evaluation["reason"],
                "confidence": evaluation["confidence"],
                "confidence_reason": evaluation["confidence_reason"],
                "review_status": review_status
            })

    # Step 6: Save results
    with open("uploads/evaluation_results.json", "w") as file:
        json.dump(results, file, indent=4)

    print("\nEvaluation Results:")

    for result in results:
        print(result)

    print("\nResults saved to uploads/evaluation_results.json")


if __name__ == "__main__":
    main()