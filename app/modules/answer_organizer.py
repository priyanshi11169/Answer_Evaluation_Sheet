import json


class AnswerOrganizer:

    def organize_answers(self, pages):

        topics = {
            "heart": [],
            "blood": [],
            "respiration": [],
            "photosynthesis": []
        }

        for page in pages:

            text = page["extracted_text"]

            # Handle OCR responses that contain JSON strings
            if isinstance(text, str):
                try:
                    parsed = json.loads(text)

                    if isinstance(parsed, dict):
                        text = parsed.get("extracted_text", text)

                except json.JSONDecodeError:
                    pass

            text = str(text)

            lower_text = text.lower()

            # Identify the topic of each page
            scores = {
                "heart": sum(
                    lower_text.count(word)
                    for word in [
                        "heart", "atrium", "ventricle",
                        "oxygenated", "deoxygenated",
                        "circulation"
                    ]
                ),

                "blood": sum(
                    lower_text.count(word)
                    for word in [
                        "blood", "plasma", "rbc",
                        "wbc", "platelets", "haemoglobin"
                    ]
                ),

                "respiration": sum(
                    lower_text.count(word)
                    for word in [
                        "respiration", "breathing",
                        "atp", "energy"
                    ]
                ),

                "photosynthesis": sum(
                    lower_text.count(word)
                    for word in [
                        "photosynthesis", "chloroplast",
                        "chlorophyll", "carbon dioxide",
                        "glucose"
                    ]
                )
            }

            topic = max(scores, key=scores.get)

            if scores[topic] > 0:
                topics[topic].append(text)

        # Match topics with answer-key question numbers
        question_mapping = {
            "1": "",
            "2": "\n\n".join(topics["photosynthesis"]),
            "3": "\n\n".join(topics["respiration"]),
            "4": "\n\n".join(topics["blood"]),
            "5": "\n\n".join(topics["heart"])
        }

        organized = {
            "questions": [
                {
                    "question_number": number,
                    "text": answer
                }
                for number, answer in question_mapping.items()
            ]
        }

        return json.dumps(
            organized,
            ensure_ascii=False,
            indent=4
        )
