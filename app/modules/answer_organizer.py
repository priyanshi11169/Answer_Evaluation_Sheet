import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class AnswerOrganizer:

    def __init__(self):
        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "qwen/qwen3.8-27b"

    def organize_answers(self, pages):

        prompt = f"""
        Organize the extracted answer sheet text question-wise.

        Instructions:
        1. Identify question numbers.
        2. Group text belonging to the same question.
        3. Combine answers that continue across pages.
        4. Do not remove diagrams or their descriptions.
        5. Do not invent missing text.

        Return valid JSON in this format:

        {{
            "questions": [
                {{
                    "question_number": "1",
                    "text": "Student answer"
                }}
            ]
        }}

        Extracted pages:
        {pages}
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