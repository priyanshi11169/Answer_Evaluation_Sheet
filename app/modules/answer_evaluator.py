import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class AnswerEvaluator:

    def __init__(self):

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY")
        )

        self.model = "openrouter/free"

    def evaluate_answers(self, questions, answer_key):

        prompt = f"""
        You are an expert answer sheet evaluator.

        Evaluate each student's answer against the reference answer.

        Student answers:
        {json.dumps(questions, ensure_ascii=False)}

        Reference answer key:
        {json.dumps(answer_key, ensure_ascii=False)}

        Instructions:
        1. Compare meaning, not just keywords.
        2. Accept differently worded but correct answers.
        3. Do not award marks for incorrect information.
        4. Award marks between zero and the maximum marks.
        5. Consider partially correct answers.
        6. Give confidence as High, Medium, or Low.
        7. Explain the marks briefly.
        8. Do not invent missing information.
        9. If handwriting is unclear, lower the confidence.
        10. Evaluate every question provided.

        Return valid JSON only:

        {{
            "results": [
                {{
                    "question_number": "1",
                    "marks_awarded": 4,
                    "max_marks": 5,
                    "reason": "Explanation",
                    "confidence": "High",
                    "confidence_reason": "The answer is clear."
                }}
            ]
        }}
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=3500
        )

        message = response.choices[0].message
        finish_reason = response.choices[0].finish_reason

        print("Evaluator model:", response.model)
        print("Finish reason:", finish_reason)

        if not message.content:
            raise ValueError("AI did not return evaluation results.")

        if finish_reason == "length":
            raise ValueError("Evaluation response was truncated.")

        result_text = message.content.strip()
        result_text = result_text.replace("```json", "").replace("```", "")

        result = json.loads(result_text)

        if "results" not in result:
            raise ValueError("Invalid evaluation response: missing results.")

        # Validate marks and confidence
        for item in result["results"]:

            marks = float(item["marks_awarded"])
            maximum = float(item["max_marks"])

            if maximum <= 0 or marks < 0 or marks > maximum:
                raise ValueError(
                    f"Invalid marks for question {item['question_number']}."
                )

            if item["confidence"] not in ["High", "Medium", "Low"]:
                raise ValueError("Invalid confidence value.")

        return result

    def check_confidence(self, confidence):

        if confidence.lower() == "low":
            return "Needs Human Review"

        return "Automatically Evaluated"
