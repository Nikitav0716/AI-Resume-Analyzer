import streamlit as st
import re
from PyPDF2 import PdfReader

# skills list
skills = ["python", "java", "sql", "machine learning", "react", "aws"]

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def extract_skills(text):
    found = []
    for skill in skills:
        if re.search(r"\b" + re.escape(skill) + r"\b", text.lower()):
            found.append(skill)
    return found

def match_score(found_skills):
    return (len(found_skills) / len(skills)) * 100

# UI
st.title("📄 AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload your Resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    text = extract_text_from_pdf(uploaded_file)

    if st.button("Analyze Resume"):
        found = extract_skills(text)
        score = match_score(found)

        st.subheader("✅ Detected Skills")
        st.write(found)

        st.subheader("📊 Match Score")
        st.write(f"{score:.2f}%")