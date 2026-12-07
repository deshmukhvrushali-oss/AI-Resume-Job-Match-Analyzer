# AI Resume & Job Match Analyzer

A beginner-to-intermediate NLP portfolio project. It compares a resume with a job description and shows:
- A text similarity score using **TF-IDF + cosine similarity**
- Skills detected in the resume
- Skills found in both the resume and job description
- Job-description skills not detected in the resume
- A downloadable plain-text analysis report

## Why this project?
It demonstrates practical Python, NLP preprocessing, feature extraction, similarity measurement, file handling, and a Streamlit interface. It is suitable as a portfolio project for Python, data science, and entry-level AI/ML opportunities.

## Features
- Upload PDF, DOCX, or TXT resumes
- Paste any job description
- Local processing; no external AI API or API key required
- Skill comparison and report download
- Clear limitations displayed in the app

## Setup (Windows)
1. Install Python 3.10 or newer.
2. Extract this project ZIP.
3. Open the project folder in VS Code.
4. Open Terminal and run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## Setup (macOS / Linux)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## How it works
1. Text is extracted from the uploaded resume.
2. Both resume and job description are cleaned and normalized.
3. `TfidfVectorizer` converts the text into numerical TF-IDF vectors.
4. Cosine similarity estimates how similar the two text documents are.
5. A transparent skill dictionary finds overlapping and missing listed skills.

## Project structure

```text
AI_Resume_Job_Match_Analyzer/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample_data/
    ├── sample_resume.txt
    └── sample_job_description.txt
```

## Limitations and responsible use
- The similarity score is **not** a hiring probability or an objective measure of candidate quality.
- Skill extraction is dictionary-based. It can miss synonyms, spelling variations, context, and skills not listed in the vocabulary.
- A scanned/image-only PDF may not contain extractable text. Use a text-based PDF, DOCX, or TXT file.
- Do not upload another person's private resume without their permission.
- Never add fabricated skills or experience to a resume just to increase the score.

## Future improvements
- Add synonym-aware skill mapping.
- Add OCR support for scanned resumes.
- Add resume section detection (education, experience, projects).
- Add a visual skill-gap chart and export to PDF.
- Add unit tests and a larger skill taxonomy.

## Author
Add your name, GitHub username, and project date here before publishing.
