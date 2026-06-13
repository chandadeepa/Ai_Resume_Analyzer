import streamlit as st
import pdfplumber

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

if uploaded_file:

    resume_text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            resume_text += page.extract_text()

    st.subheader("Resume Content")
    st.write(resume_text)

    skills = [
        "python",
        "java",
        "sql",
        "html",
        "css",
        "machine learning"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    st.subheader("Skills Found")
    st.write(found_skills)

    ats_score = len(found_skills) * 15

    st.subheader("ATS Score")
    st.write(f"{ats_score}%")

    if ats_score < 50:
        st.warning("Need More Skills")
    else:
        st.success("Good Resume")