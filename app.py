import streamlit as st
import pandas as pd

from resume_parser import extract_text_from_resume
from job_matcher import get_job_recommendations

st.title("Job Recommendation System for Freshers")
st.write("Upload your resume (PDF) to get job recommendations")

resume_file = st.file_uploader("Upload Resume (PDF only)", type="pdf")

# Load jobs
jobs = pd.read_csv("jobs.csv")

if resume_file is not None:
    # Extract resume text
    resume_text = extract_text_from_resume(resume_file)

    # Get job descriptions
    job_descriptions = jobs["description"].tolist()

    # Get similarity scores
    scores = get_job_recommendations(resume_text, job_descriptions)

    # Create match percentage column (NO SPACE)
    jobs["match_percentage"] = (scores * 100).round(2)

    # Sort jobs AFTER column is created
    jobs = jobs.sort_values(by="match_percentage", ascending=False)

    st.subheader("Recommended Jobs")
    st.table(jobs.head(5))

else:
    st.info("Please upload a resume to see job recommendations.")