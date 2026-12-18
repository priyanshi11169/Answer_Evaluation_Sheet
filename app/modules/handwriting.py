import os
import base64
import tempfile
from PIL import Image
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class HandwritingReader:

    def __init__(self):
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY")
        )
        self.model = "openrouter/free"

    def _read_image(self, image_path):

        with open(image_path, "rb") as f:
            image_data = base64.b64encode(
                f.read()
            ).decode("utf-8")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": """
                        Transcribe all handwritten text.
                        Preserve question numbers, headings,
                        answers and tables.
                        Mark unreadable words as [ILLEGIBLE].
                        Do not guess or explain.
                        Return only the transcription.
                        """
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{image_data}"
                        }
                    }
                ]
            }],
            temperature=0.1,
            max_tokens=5000
        )

        choice = response.choices[0]

        print("Model:", response.model)
        print("Finish reason:", choice.finish_reason)

        if choice.finish_reason == "length":
            raise ValueError("Transcription truncated.")

        if not choice.message.content:
            raise ValueError("Empty AI response.")

        return choice.message.content

    def extract_text(self, image_path):

        try:
            return self._read_image(image_path)

        except ValueError:
            print("Splitting page into two sections...")

        image = Image.open(image_path)
        width, height = image.size
        middle = height // 2

        sections = [
            image.crop((0, 0, width, middle)),
            image.crop((0, middle, width, height))
        ]

        extracted_parts = []

        for index, section in enumerate(sections):

            temp_path = None

            try:
                with tempfile.NamedTemporaryFile(
                    suffix=".png",
                    delete=False
                ) as temp:
                    temp_path = temp.name

                section.save(temp_path)

                print(f"Reading section {index + 1}...")

                text = self._read_image(temp_path)
                extracted_parts.append(text)

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

        return "\n\n".join(extracted_parts)
