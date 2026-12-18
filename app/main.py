import json
import os

from app.modules.pdf_processor import convert_pdf_to_images
from app.modules.handwriting import HandwritingReader
from app.modules.answer_organizer import AnswerOrganizer
from app.modules.answer_evaluator import AnswerEvaluator


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_json(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    return None


def clean_json_response(response):
    response = response.strip()

    if response.startswith("```"):
        response = response.replace("```json", "", 1)
        response = response.replace("```", "")

    return json.loads(response.strip())


def main():

    os.makedirs("uploads/sample", exist_ok=True)

    print("\n===== AI ANSWER SHEET EVALUATION =====")

    # STEP 1: Convert PDF into images
    pdf_result = convert_pdf_to_images(
        "uploads/Science.pdf",
        "uploads/sample"
    )

    print("PDF converted successfully.")
    print("Total pages:", pdf_result["total_pages"])

    # STEP 2: Extract handwriting
    pages = load_json("uploads/extracted_pages.json")

    if pages is None:
        pages = []

    completed_pages = {
        page["page_number"]: page
        for page in pages
    }

    reader = HandwritingReader()

    for page in pdf_result["pages"]:

        page_number = page["page_number"]

        if page_number in completed_pages:
            print(f"Page {page_number} already processed. Skipping...")
            continue

        print(f"Reading handwriting from page {page_number}...")

        try:
            extracted_text = reader.extract_text(
                page["image_path"]
            )

            completed_pages[page_number] = {
                "page_number": page_number,
                "extracted_text": extracted_text
            }

            pages = sorted(
                completed_pages.values(),
                key=lambda x: x["page_number"]
            )

            save_json("uploads/extracted_pages.json", pages)

        except Exception as e:
            print(f"\nError processing page {page_number}: {e}")
            print("Previously completed pages have been saved.")
            print("Run the program again to retry this page.")
            return

    pages = sorted(
        completed_pages.values(),
        key=lambda x: x["page_number"]
    )

    if len(pages) != pdf_result["total_pages"]:
        print("ERROR: Some pages are missing. Evaluation stopped.")
        return

    print("Handwriting extraction completed.")

    # STEP 3: Organize answers question-wise
    print("\nOrganizing answers...")

    organizer = AnswerOrganizer()

    organized_text = organizer.organize_answers(pages)

    organized_answers = clean_json_response(organized_text)

    save_json(
        "uploads/organized_answers.json",
        organized_answers
    )

    print("Answer organization completed.")

    # STEP 4: Load answer key
    with open(
        "uploads/answer_key.json",
        "r",
        encoding="utf-8"
    ) as file:
        answer_key = json.load(file)

    # STEP 5: Evaluate student answers
    print("\nEvaluating student answers...")

    evaluator = AnswerEvaluator()

    evaluation = evaluator.evaluate_answers(
        organized_answers["questions"],
        answer_key
    )

    results = []

    for item in evaluation["results"]:

        question_number = str(item["question_number"])

        student_answer = next(
            (
                q["text"]
                for q in organized_answers["questions"]
                if str(q["question_number"]) == question_number
            ),
            ""
        )

        confidence = item["confidence"]

        results.append({
            "question_number": question_number,
            "student_answer": student_answer,
            "marks_awarded": item["marks_awarded"],
            "max_marks": item["max_marks"],
            "reason": item["reason"],
            "confidence": confidence,
            "confidence_reason": (
                "No student answer was found in the uploaded answer sheet."
                if not student_answer.strip()
                else item["confidence_reason"]
            ),
            "review_status": (
                "Needs Human Review"
                if not student_answer.strip() or confidence == "Low"
                else "Automatically Evaluated"
            )
        })

    # STEP 6: Save evaluation results
    save_json(
        "uploads/evaluation_results.json",
        results
    )

    print("\n===== FINAL EVALUATION RESULTS =====")

    for result in results:
        print(
            json.dumps(
                result,
                indent=4,
                ensure_ascii=False
            )
        )

    print("\nResults saved to uploads/evaluation_results.json")
    print("\nAI evaluation completed.")


if __name__ == "__main__":
    main()
