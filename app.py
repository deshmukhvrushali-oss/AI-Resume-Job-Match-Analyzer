import re
from io import BytesIO
from pathlib import Path

import docx2txt
import pdfplumber
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI Resume & Job Match Analyzer", page_icon="🎯", layout="wide")

SKILLS = [
    "python", "java", "c++", "sql", "machine learning", "deep learning",
    "artificial intelligence", "data science", "data analysis", "pandas",
    "numpy", "scikit-learn", "tensorflow", "pytorch", "opencv", "nlp",
    "natural language processing", "computer vision", "streamlit", "flask",
    "django", "fastapi", "html", "css", "javascript", "react", "git",
    "github", "linux", "windows", "networking", "cybersecurity",
    "communication", "problem solving", "excel", "power bi", "tableau",
    "aws", "azure", "docker", "rest api", "mongodb", "mysql", "postgresql",
    "data structures", "algorithms", "oop", "statistics", "mathematics",
    "generative ai", "large language models", "llm", "rag"
]

def extract_text(uploaded_file):
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        chunks = []
        with pdfplumber.open(BytesIO(data)) as pdf:
            for page in pdf.pages:
                chunks.append(page.extract_text() or "")
        return "\n".join(chunks)
    if name.endswith(".docx"):
        temp_path = Path("temp_resume.docx")
        temp_path.write_bytes(data)
        try:
            return docx2txt.process(str(temp_path))
        finally:
            temp_path.unlink(missing_ok=True)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")
    raise ValueError("Please upload a PDF, DOCX, or TXT file.")

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def find_skills(text):
    normalized = clean_text(text)
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, normalized):
            found.append(skill)
    return sorted(set(found))

def calculate_similarity(resume_text, job_text):
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform([resume_text, job_text])
    return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0] * 100)

def make_report(score, matched, missing, resume_skills, job_skills):
    lines = [
        "AI RESUME & JOB MATCH ANALYSIS",
        "=" * 34,
        f"Text similarity score: {score:.1f}%",
        "",
        f"Resume skills found ({len(resume_skills)}): " + ", ".join(resume_skills),
        f"Skills matched ({len(matched)}): " + ", ".join(matched),
        f"Skills to consider learning ({len(missing)}): " + ", ".join(missing),
        "",
        "Note: This is an indicative keyword and text-similarity analysis, not a hiring decision."
    ]
    return "\n".join(lines)

st.title("🎯 AI Resume & Job Match Analyzer")
st.caption("A privacy-friendly NLP project that compares a resume with a job description.")
st.info("Your uploaded resume is processed locally by this app. It is not sent to an external AI service.")

left, right = st.columns([1, 1])
with left:
    st.subheader("1. Upload your resume")
    resume_file = st.file_uploader("Choose PDF, DOCX or TXT", type=["pdf", "docx", "txt"])
with right:
    st.subheader("2. Add the job description")
    job_description = st.text_area(
        "Paste the complete job description here",
        height=220,
        placeholder="Example: We are looking for a Python developer with SQL, machine learning..."
    )

if st.button("Analyze Resume", type="primary", use_container_width=True):
    if not resume_file or not job_description.strip():
        st.error("Please upload a resume and paste a job description.")
    else:
        try:
            resume_text = extract_text(resume_file)
            if len(resume_text.strip()) < 30:
                st.error("Very little text could be extracted. If this is a scanned PDF, convert it to a text-based PDF or upload DOCX/TXT.")
                st.stop()

            resume_clean = clean_text(resume_text)
            job_clean = clean_text(job_description)
            score = calculate_similarity(resume_clean, job_clean)
            resume_skills = find_skills(resume_text)
            job_skills = find_skills(job_description)
            matched = sorted(set(resume_skills) & set(job_skills))
            missing = sorted(set(job_skills) - set(resume_skills))

            st.divider()
            st.subheader("📊 Analysis Results")
            a, b, c = st.columns(3)
            a.metric("Text similarity", f"{score:.1f}%")
            b.metric("Matched skills", len(matched))
            c.metric("Skills to build", len(missing))
            st.progress(min(int(score), 100))

            if score >= 65:
                st.success("Good initial alignment. Tailor your resume to the exact role and verify every claim.")
            elif score >= 40:
                st.warning("Partial alignment. Highlight relevant projects and build the missing skills.")
            else:
                st.info("Low text alignment. Review the required skills and compare them with your actual experience.")

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### ✅ Skills found in both")
                if matched:
                    st.write(" • ".join(matched))
                else:
                    st.write("No exact skill matches detected.")
            with col2:
                st.markdown("#### 📚 Skills mentioned in job description but not detected in resume")
                if missing:
                    st.write(" • ".join(missing))
                else:
                    st.write("No missing skills detected from this skill list.")

            with st.expander("See skills detected in your resume"):
                st.write(", ".join(resume_skills) if resume_skills else "No listed skills detected.")
            with st.expander("See skills detected in the job description"):
                st.write(", ".join(job_skills) if job_skills else "No listed skills detected.")

            report = make_report(score, matched, missing, resume_skills, job_skills)
            st.download_button(
                "⬇️ Download analysis report",
                data=report,
                file_name="resume_job_match_report.txt",
                mime="text/plain",
                use_container_width=True
            )
            st.caption("How it works: TF-IDF + cosine similarity for text comparison, plus a transparent rule-based skill matcher.")
        except Exception as exc:
            st.error(f"Could not analyze this file: {exc}")

with st.expander("ℹ️ Project information"):
    st.write("""
    **Tech stack:** Python, Streamlit, scikit-learn, TF-IDF, cosine similarity,
    pdfplumber and docx2txt.

    **Important limitation:** The score is a text similarity indicator, not a probability
    of getting hired. Skill detection uses a predefined vocabulary and may miss synonyms,
    context, spelling variations or skills not included in the list.
    """)
