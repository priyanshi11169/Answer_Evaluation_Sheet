# AI-Based Answer Sheet Evaluation System

An AI-powered system that automates the evaluation of handwritten student answer sheets using handwriting recognition, Large Language Models (LLMs), and semantic answer comparison.

The system extracts handwritten responses from PDF answer sheets, organizes them question-wise, evaluates them against reference answers, and generates marks with confidence levels and explanations.

## Overview

Manual evaluation of handwritten answer sheets is time-consuming and requires significant effort.

This project aims to automate the evaluation process through an AI-powered pipeline that understands the meaning of student responses rather than relying only on exact keyword matching.

## Features

- PDF-to-image conversion.
- AI-based handwriting extraction.
- Question-wise answer organization.
- Combining answers across multiple pages.
- Semantic answer evaluation.
- Automated marks allocation.
- Evaluation explanations.
- Confidence-level generation.
- Human review flagging for low-confidence results.
- JSON-based evaluation output.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyMuPDF | PDF processing and page-to-image conversion |
| Groq API | Access to hosted AI models |
| Qwen3.8-27B | AI model used for handwriting extraction, organization and evaluation |
| Groq Python SDK | API integration |
| python-dotenv | Environment variable management |
| JSON | Input and output data storage |

## AI Model

**Model:** `qwen/qwen3.8-27b`

The model is accessed through the Groq API.

It performs three major tasks:

1. **Handwriting Extraction:** Reads handwritten responses from page images and identifies unclear text.
2. **Answer Organization:** Organizes extracted text question-wise and combines answers continuing across pages.
3. **Answer Evaluation:** Compares student answers with reference answers and generates marks, explanations and confidence levels.

## System Architecture

```text
        PDF Answer Sheet
                |
                v
        PDF Processing
             PyMuPDF
                |
                v
          Page Images
                |
                v
      Handwriting Extraction
          Qwen via Groq
                |
                v
         Extracted Text
                |
                v
        Answer Organizer
          Qwen via Groq
                |
                v
      Question-wise Answers
                |
                v
           Answer Key
                |
                v
        Answer Evaluator
          Qwen via Groq
                |
                v
        Marks + Explanation
                |
                v
        Confidence Check
                |
                v
         Human Review Flag
                |
                v
           JSON Output
```

## Project Workflow

### 1. PDF Processing

**Library:** PyMuPDF

The input PDF answer sheet is converted into individual page images.

These images are passed to the handwriting recognition module.

### 2. Handwriting Extraction

**Technology:** Groq API + Qwen3.8-27B

The AI vision model extracts handwritten text from page images.

The extraction prompt instructs the model to:
- Extract readable handwritten text.
- Identify question numbers.
- Preserve paragraphs and mathematical expressions.
- Mark unclear words as `[ILLEGIBLE]`.
- Identify crossed-out text.

### 3. Answer Organization

**Technology:** Groq API + Qwen3.8-27B

Extracted text from different pages is passed to the answer organizer.

It:
- Identifies question numbers.
- Groups text belonging to the same question.
- Combines answers continuing across pages.
- Preserves the original meaning of responses.

The organized answers are returned in JSON format.

### 4. Semantic Answer Evaluation

**Technology:** Groq API + Qwen3.8-27B

Each student answer is compared with its corresponding reference answer.

The evaluator considers:
- Meaning and correctness.
- Important concepts.
- Partially correct information.
- Maximum marks assigned to the question.

The evaluation generates:
- Marks awarded.
- Maximum marks.
- Evaluation reason.
- Confidence level.
- Confidence explanation.

### 5. Confidence Assessment

The system checks the confidence level returned by the evaluator.

| Confidence | System Action |
|---|---|
| High | Automatically Evaluated |
| Medium | Automatically Evaluated |
| Low | Needs Human Review |

Low-confidence answers are flagged for manual verification.

### 6. Result Generation

Final evaluation results are stored in:

`uploads/evaluation_results.json`

Each result contains:

- Question number
- Student answer
- Marks awarded
- Maximum marks
- Evaluation reason
- Confidence level
- Confidence reason
- Review status

## Project Structure

```text
Answer_Evaluation_Sheet/
│
├── app/
│   ├── main.py
│   │
│   └── modules/
│       ├── pdf_processor.py
│       ├── handwriting.py
│       ├── answer_organizer.py
│       └── answer_evaluator.py
│
├── tests/
│   ├── test_pdf.py
│   ├── test_hand.py
│   ├── test_organizer.py
│   └── test_evaluator.py
│
├── uploads/
│   ├── Science.pdf
│   ├── answer_key.json
│   ├── evaluation_results.json
│   └── sample/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10+
- Groq API key
- Internet connection

### 1. Clone the Repository

```bash
git clone https://github.com/priyanshi11169/Answer_Evaluation_Sheet.git

cd Answer_Evaluation_Sheet
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Do not upload your API key to GitHub.

### 5. Prepare Input Files

Place your PDF answer sheet inside the `uploads` directory.

Create `answer_key.json` containing reference answers and maximum marks.

Example:

```json
{
    "1": {
        "reference_answer": "Photosynthesis is the process by which green plants use sunlight to prepare food.",
        "max_marks": 5
    },
    "2": {
        "reference_answer": "Iron oxide reacts with carbon monoxide to produce iron and carbon dioxide.",
        "max_marks": 2
    }
}
```

### 6. Run the Application

From the project root:

```bash
python -m app.main
```

### 7. View Evaluation Results

After successful execution, results are saved to:

```text
uploads/evaluation_results.json
```

## Testing

The project contains individual tests for its main modules.

Run them using:

```bash
python -m tests.test_pdf
python -m tests.test_hand
python -m tests.test_organizer
python -m tests.test_evaluator
```

## Current Limitations

- Handwriting recognition depends on image quality and handwriting clarity.
- Complex diagrams and mathematical expressions may require manual verification.
- AI-generated marks may differ from human examiner judgments.
- Low-confidence answers require human review.
- Evaluation quality depends on the reference answer key.

## Future Improvements

- Improve recognition of difficult handwriting.
- Improve diagram and mathematical expression handling.
- Test evaluation reliability on larger datasets.
- Improve confidence estimation and human-review mechanisms.

## Author

**Priyanshi Tiwari**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [priyanshi11169](https://github.com/priyanshi11169)

## License

Developed as an AI/ML engineering project.
