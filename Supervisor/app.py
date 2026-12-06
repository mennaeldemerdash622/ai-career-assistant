import os

import streamlit as st

DEMO = """
Find Junior Data Analyst jobs in Cairo, Egypt and shortlist them
based on SQL and Excel skills.

Use the top shortlisted job to compare my CV with the job description,
rewrite two CV bullets, and draft a short cover letter.

Then give me technical and behavioral interview questions for a
Junior Data Analyst and review my practice answer.

CV:
Recent statistics graduate. Built an Excel sales dashboard for a course
project and used SQL joins to analyze order records.

Practice question:
Tell me about a time you used data to explain a trend.

Practice answer:
I built an Excel dashboard and noticed a change in sales.
"""
INTERVIEW = "Give me technical and behavioral interview questions for a Junior Data Analyst."

st.set_page_config(page_title="AI Career Assistant", page_icon="📋")
st.title("AI Career Assistant")
st.caption("Job search · Application materials · Interview practice")
st.info("The default demo uses fictional job listings. Use sample CV data. Groq processes your request.")

if "request" not in st.session_state:
    st.session_state.request = INTERVIEW


def load_example(request):
    st.session_state.request = request


full, short = st.columns(2)
full.button("Full workflow example", on_click=load_example, args=(DEMO,))
short.button("Interview example", on_click=load_example, args=(INTERVIEW,))

with st.form("career_request"):
    request = st.text_area("Your request", key="request", height=240)
    submitted = st.form_submit_button("Run", type="primary")

if submitted:
    if not request.strip():
        st.warning("Enter a request first.")
    elif not os.getenv("GROQ_API_KEY"):
        st.error("Set GROQ_API_KEY in the environment or Streamlit Secrets.")
    else:
        steps = []

        def record_step(worker, task):
            steps.append((worker, task))

        try:
            from workflow import run_career_request

            with st.spinner("Running your request…"):
                result = run_career_request(request.strip(), trace=record_step)
        except Exception:
            st.error("The request could not finish. Check the model key, connection, or provider rate limit.")
        else:
            st.markdown(result)

        if steps:
            with st.expander("Execution trace"):
                for worker, task in steps:
                    st.text(f"{worker} → {task}")
