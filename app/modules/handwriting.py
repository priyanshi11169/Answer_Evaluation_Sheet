import os
import base64
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


class HandwritingReader:

    def __init__(self):

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model = "qwen/qwen3.8-27b"

    def extract_text(self, image_path):

        # Read image and convert to Base64
        with open(image_path, "rb") as image_file:
            image_data = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        prompt = """
        You are an expert handwriting recognition system.

        Read the handwritten answer sheet carefully.

        Instructions:
        1. Extract all readable handwritten text.
        2. Identify question numbers.
        3. Preserve paragraphs and original meaning.
        4. Do not invent missing words.
        5. Mark unclear words as [ILLEGIBLE].
        6. Identify crossed-out text separately.
        7. Preserve mathematical expressions.

        Return valid JSON:

        {
            "page_number": 1,
            "extracted_text": "",
            "unclear_regions": [],
            "crossed_out_text": []
        }
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_data}"
                            }
                        }
                    ]
                }
            ],
            temperature=0.2,
            max_tokens=800
        )

        return response.choices[0].message.content