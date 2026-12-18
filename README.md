# AI-Based Answer Sheet Evaluation System

An AI-powered Python application that automates the evaluation of handwritten student answer sheets using Vision AI and Large Language Models (LLMs).

The system extracts handwritten answers from PDF files, organizes them question-wise, compares them with a reference answer key, and generates marks, explanations, and confidence levels.

In 9th Point That's How Actual Application Output will Look.

## 1. Key Features

- Converts PDF answer sheets into images.
- Extracts handwritten text using Vision AI.
- Organizes extracted answers question-wise.
- Evaluates answers using semantic comparison with reference answers.
- Automatically assigns marks based on correctness and completeness.
- Generates evaluation explanations and confidence levels.
- Flags blank and low-confidence answers for human review.
- Saves intermediate and final results in JSON format.
- Supports resuming handwriting extraction without reprocessing successfully completed pages.

## 2. Technologies Used

| Technology        | Purpose                   |
| ----------------- | ------------------------- |
| Python            | Core application          |
| PyMuPDF           | PDF processing            |
| Pillow            | Image processing          |
| OpenAI Python SDK | API communication         |
| OpenRouter API    | Vision AI and LLM access  |
| JSON              | Input and output storage  |
| python-dotenv     | Environment configuration |

**AI Model:** `openrouter/free` through OpenRouter. The actual model may vary depending on availability.

## 3. Project Structure

```text
Answer Sheet Evaluation/
│
├── app/                         # Main application source code
│   ├── main.py                  # Runs the complete evaluation pipeline
│   └── modules/                 # Individual processing and evaluation modules
│       ├── pdf_processor.py     # Converts PDF pages into images
│       ├── handwriting.py       # Extracts handwritten text using Vision AI
│       ├── answer_organizer.py  # Organizes extracted answers question-wise
│       └── answer_evaluator.py  # Evaluates answers and assigns marks
│
├── tests/                       # Test files for individual modules
│   ├── test_pdf.py              # Tests PDF processing
│   ├── test_hand.py             # Tests handwriting extraction
│   ├── test_organizer.py        # Tests answer organization
│   └── test_evaluator.py        # Tests answer evaluation
│
├── uploads/                     # Input files and generated application outputs
│   ├── Science.pdf              # Sample handwritten answer sheet
│   ├── answer_key.json          # Reference answers and maximum marks
│   ├── sample/                  # Images generated from PDF pages
│   ├── extracted_pages.json     # Extracted handwritten text
│   ├── organized_answers.json   # Question-wise organized answers
│   └── evaluation_results.json  # Final marks and evaluation details
│
├── .env                         
├── .gitignore                   
├── requirements.txt             
└── README.md                    
```

## 4. Implementation Workflow

The application follows a modular, sequential pipeline.

### Step 1: PDF Processing

**File:** `pdf_processor.py`

- Loads the student's answer sheet.
- Extracts the total number of pages.
- Converts PDF pages into images.
- Stores generated images in `uploads/sample/`.

### Step 2: Handwriting Recognition

**File:** `handwriting.py`

- Sends page images to a Vision AI model through OpenRouter.
- Extracts handwritten text and question content.
- Identifies unclear regions and crossed-out text where possible.
- Handles long responses using image splitting.
- Saves extracted content in `extracted_pages.json`.

### Step 3: Answer Organization

**File:** `answer_organizer.py`

- Uses predefined topic keywords to identify relevant content.
- Groups extracted answers according to configured question-topic mappings.
- Generates question-wise organized answers.

### Step 4: Answer Evaluation

**File:** `answer_evaluator.py`

- Compares student answers with reference answers.
- Uses semantic understanding rather than exact text matching.
- Evaluates correctness, relevance, and completeness.
- Generates marks, evaluation reasons, and confidence information.

### Step 5: Confidence and Human Review

**File:** `main.py`

- Assigns confidence levels: High, Medium, or Low.
- Flags blank and low-confidence answers for human review.
- Marks other evaluated answers as automatically evaluated.

### Step 6: Result Generation

- Saves final evaluation results in JSON format.
- Displays evaluation information in the terminal.

## 5. Sample Input Files

The project includes sample assessment inputs inside `uploads/`.

| File              | Description                             |
| ----------------- | --------------------------------------- |
| `Science.pdf`     | Sample handwritten student answer sheet |
| `answer_key.json` | Reference answers and maximum marks     |

These files demonstrate the complete evaluation pipeline.

## 6. Generated Outputs

| File                              | Description                     |
| --------------------------------- | ------------------------------- |
| `uploads/sample/`                 | Images converted from PDF pages |
| `uploads/extracted_pages.json`    | Handwriting recognition results |
| `uploads/organized_answers.json`  | Question-wise organized answers |
| `uploads/evaluation_results.json` | Final evaluation results        |

### Final Output Format

Each question's evaluation contains:

```json
{
    "question_number": "2",
    "student_answer": "Extracted handwritten answer...",
    "marks_awarded": 5,
    "max_marks": 5,
    "reason": "Explanation for awarded marks.",
    "confidence": "High",
    "confidence_reason": "Explanation of confidence.",
    "review_status": "Automatically Evaluated"
}
```

### Sample Evaluation Results

The application was executed using the included Science answer sheet.

| Question  | Topic                |     Marks |
| --------- | -------------------- | --------: |
| Q1        | Nutrition in Amoeba  |       0/5 |
| Q2        | Photosynthesis       |       5/5 |
| Q3        | Respiration          |       3/5 |
| Q4        | Blood                |       5/5 |
| Q5        | Four-Chambered Heart |       4/5 |
| **Total** |                      | **17/25** |

Q1 was not found in the uploaded answer sheet and was flagged for human review.

**Complete results:** `uploads/evaluation_results.json`

The JSON file contains the complete extracted answers, marks, explanations, and review status.

## 7. Installation and Execution

### Prerequisites

- Python 3.10 or compatible version.
- Git.
- Internet connection.
- OpenRouter API key.

### Clone the Repository

```bash
git clone https://github.com/priyanshi11169/Answer_Evaluation_Sheet.git

cd Answer_Evaluation_Sheet
```

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Use your own OpenRouter API key.

### Run the Application

```bash
python -m app.main
```

The application reads:

- `uploads/Science.pdf`
- `uploads/answer_key.json`

It processes the inputs and saves generated outputs inside `uploads/`.

## 8. Testing

Individual modules can be tested using:

```bash
python -m tests.test_pdf
python -m tests.test_hand
python -m tests.test_organizer
python -m tests.test_evaluator
```

Check Python compilation:

```bash
python -m compileall app tests
```

AI-dependent tests require a valid API key and internet connection.

## 9.  Actual Application Output

The following is an example of the actual evaluation output generated by running the project using the included Science answer sheet and reference answer key.

### Terminal Output / Evaluation Results

The application generates a structured JSON result for every question.

Each result contains:

- Question number
- Extracted student answer
- Marks awarded
- Maximum marks
- Evaluation explanation
- Confidence level
- Confidence explanation
- Review status

### Sample Output

```json
[
    {
        "question_number": "1",
        "student_answer": "",
        "marks_awarded": 0,
        "max_marks": 5,
        "reason": "No student answer was provided.",
        "confidence": "Low",
        "confidence_reason": "No student answer was found in the uploaded answer sheet.",
        "review_status": "Needs Human Review"
    },
    {
        "question_number": "2",
        "student_answer": "The process by which green plants make their own food using sunlight...",
        "marks_awarded": 5,
        "max_marks": 5,
        "reason": "The student correctly defines photosynthesis, identifies the chloroplast and leaf, provides the balanced equation, and explains the source of released oxygen.",
        "confidence": "High",
        "confidence_reason": "The answer is clear, complete, and matches the reference answer in all essential aspects.",
        "review_status": "Automatically Evaluated"
    },
    {
        "question_number": "3",
        "student_answer": "The process of breaking down food to release energy in the form of ATP is called respiration...",
        "marks_awarded": 3,
        "max_marks": 5,
        "reason": "The student correctly defines respiration and distinguishes it from breathing. However, the balanced chemical equation is missing.",
        "confidence": "High",
        "confidence_reason": "The provided answer is legible and the omission of the equation is clear.",
        "review_status": "Automatically Evaluated"
    },
    {
        "question_number": "4",
        "student_answer": "Blood is a red coloured body fluid (connective tissue)...",
        "marks_awarded": 5,
        "max_marks": 5,
        "reason": "The student accurately describes blood and explains the functions of plasma, RBCs, WBCs, and platelets.",
        "confidence": "High",
        "confidence_reason": "The answer is comprehensive and matches the reference answer.",
        "review_status": "Automatically Evaluated"
    },
    {
        "question_number": "5",
        "student_answer": "The student explains the advantages of a four-chambered heart, double circulation, and differences between atria and ventricles...",
        "marks_awarded": 4,
        "max_marks": 5,
        "reason": "The student explains the advantages of a four-chambered heart but does not explicitly identify all four chambers or describe the complete blood flow pathway.",
        "confidence": "High",
        "confidence_reason": "The answer is clear and detailed, but some specific information is missing.",
        "review_status": "Automatically Evaluated"
    }
]
```

*Note: Student answer text and explanations above are shortened for documentation readability. The actual `uploads/evaluation_results.json` contains the complete extracted answers and evaluation explanations.*

### Final Marks Summary

| Question | Marks Obtained | Maximum Marks | Review Status |
|---|---:|---:|---|
| Q1 | 0 | 5 | Needs Human Review |
| Q2 | 5 | 5 | Automatically Evaluated |
| Q3 | 3 | 5 | Automatically Evaluated |
| Q4 | 5 | 5 | Automatically Evaluated |
| Q5 | 4 | 5 | Automatically Evaluated |
| **Total** | **17** | **25** | |

### Where to Find the Actual Output

After running the application, the generated results can be found here:

```text
uploads/
│
├── Science.pdf
├── answer_key.json
├── sample/
│   ├── page_1.png
│   ├── page_2.png
│   └── ...
│
├── extracted_pages.json
├── organized_answers.json
└── evaluation_results.json
```

The `evaluation_results.json` file contains the complete question-wise evaluation, including extracted answers, marks, explanations, confidence levels, and human review status.

The included JSON file also serves as a sample of the application's previously generated results.

## 10 Current Limitations

- AI-generated marks and explanations may vary between executions.
- Free AI model availability and API usage limits may affect execution.
- Human verification is recommended for unclear and low-confidence answers.

## 11. Future Enhancements

- Automatic question detection and answer mapping.
- Support for multiple subjects and examination formats.
- Improved handwriting and layout recognition.

## 12. Conclusion

This project demonstrates an end-to-end AI-based approach to handwritten answer sheet evaluation by integrating PDF processing, Vision AI, semantic understanding, and structured result generation.

---

**Project:** AI-Based Answer Sheet Evaluation System
**Language:** Python
**AI Integration:** OpenRouter API

