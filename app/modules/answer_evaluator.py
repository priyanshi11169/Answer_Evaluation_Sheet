import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class AnswerEvaluator:

    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "qwen/qwen3.8-27b"

    def evaluate_answer(self, student_answer, reference_answer, max_marks):

        prompt = f"""
        Evaluate the student's answer against the reference answer.

        Student Answer:
        {student_answer}

        Reference Answer:
        {reference_answer}

        Maximum Marks: {max_marks}

        Instructions:
        1. Compare meaning, not just keywords.
        2. Give marks based on correctness.
        3. Accept differently worded but correct answers.
        4. Do not award marks for incorrect information.
        5. Give confidence: High, Medium, or Low.
        6. Explain the reason briefly.

        Return valid JSON:

        {{
            "marks_awarded": 0,
            "max_marks": {max_marks},
            "reason": "",
            "confidence": "",
            "confidence_reason": ""
        }}
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=800
        )

        return response.choices[0].message.content

    def check_confidence(self, confidence):

        if confidence.lower() == "low":
            return "Needs Human Review"

        return "Automatically Evaluated"