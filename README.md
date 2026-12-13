# AI Resume & Job Match Analyzer

A Python + NLP portfolio project that compares a candidate's resume with a job description and highlights relevant skills and potential skill gaps.

## Features

- Upload resumes in **PDF, DOCX, or TXT** format.
- Paste a job description for comparison.
- Calculate a text similarity score using **TF-IDF and cosine similarity**.
- Extract skills using a transparent, editable skill dictionary.
- Show matched skills and skills not detected in the resume.
- Download a plain-text analysis report.
- Process documents locally in the Streamlit app; no external AI API key is required.

## Tech Stack

- Python 3.10+
- Streamlit
- scikit-learn
- TF-IDF, cosine similarity
- pdfplumber
- docx2txt

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/deshmukhvrushali-oss/AI-Resume-Job-Match-Analyzer.git
cd AI-Resume-Job-Match-Analyzer
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies and start the app

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed in the terminal (usually `http://localhost:8501`).

## How It Works

1. The app extracts text from the uploaded resume.
2. It normalizes the resume and job-description text.
3. TF-IDF converts the text into weighted numerical features.
4. Cosine similarity estimates textual overlap between the two documents.
5. A rule-based skill dictionary identifies listed skills in each document.
6. The app displays the similarity score, matched skills, potential gaps, and a downloadable report.

## Project Structure

```text
AI-Resume-Job-Match-Analyzer/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample_data/
    ├── sample_resume.txt
    └── sample_job_description.txt
```

## Important Limitations

- The similarity score measures **text similarity**, not a candidate's quality or probability of getting hired.
- Skill extraction is dictionary-based and may miss synonyms, context, and skills not included in the vocabulary.
- Scanned/image-only PDFs may not yield extractable text.
- The tool is an assistive project, not an automated hiring decision system.
- Do not upload another person's private resume without their permission.

## Possible Improvements

- Add synonym-aware skill matching.
- Add OCR support for scanned resumes.
- Detect resume sections such as education, experience, and projects.
- Add visual skill-gap charts and PDF report export.
- Expand automated tests and the skill vocabulary.

## Author

**Vrushali Tushar Deshmukh**  
BE — Artificial Intelligence & Machine Learning  
GitHub: [@deshmukhvrushali-oss](https://github.com/deshmukhvrushali-oss)
