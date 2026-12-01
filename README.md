# AI Career Assistant

A multi-agent career assistant that turns one request into a job shortlist, tailored application materials, or interview practice. Built with Python, LangGraph, and Groq’s `openai/gpt-oss-120b`.

[Open the notebook in Google Colab](https://colab.research.google.com/github/mennaeldemerdash622/ai-career-assistant/blob/feature/multi-agent-career-assistant/AI_Career_Assistant.ipynb) · [Browse the notebook on GitHub](AI_Career_Assistant.ipynb)

## What it does

| Specialist | What you can ask for | Tools |
|---|---|---|
| Job search | Find openings by role and location, then rank them by your preferences | `search_jobs`, `shortlist_jobs` |
| Application | Compare your CV with a job description, revise CV bullets, or draft a cover letter | `analyze_cv`, `tailor_cv_bullets`, `write_cover_letter` |
| Interview | Generate role-specific practice questions or get feedback on a practice answer | `generate_interview_questions`, `review_interview_answer` |

The project extends the original single-agent design with three specialists. The supervisor creates a structured task plan from the request. LangGraph routes only the requested tasks and their dependencies, passes results between stages, and reports missing inputs. For example, the application specialist can use the top shortlisted job description to tailor a CV.

## Try it in Colab

1. Open the [notebook](https://colab.research.google.com/github/mennaeldemerdash622/ai-career-assistant/blob/feature/multi-agent-career-assistant/AI_Career_Assistant.ipynb).
2. Add `GROQ_API_KEY` to **Colab Secrets** and enable notebook access, or enter it in the hidden prompt.
3. Run the setup and workflow cells in order, including the JSON planner setup. Run **Step 8** for the full and interview-only examples, and **Step 9** for the missing-input check.

To try a browser interface, run the optional **Gradio** cells at the end and open the share link. The link is temporary and depends on the active Colab session.

## Example requests

| Try | What to look for in the result |
|---|---|
| Run the full sample in Step 8 | Three specialists and seven tool results. The selected listing is used to tailor the CV. |
| “Give me technical and behavioral interview questions for a Junior Data Analyst.” | Only the interview specialist runs `generate_interview_questions`. |
| “Review my CV for this job.” | The response identifies the missing CV and job description. |

## Run the Streamlit app locally

Use Python 3.11 or 3.12. Set `GROQ_API_KEY` in your environment or in the local file `.streamlit/secrets.toml`.

```toml
GROQ_API_KEY = "your-key-here"
```

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Choose **Interview example** or **Full workflow example**, then press **Run**. Expand **Execution trace** to see which tools returned results.

## Search modes and generated drafts

- **Demo mode** is the default. It uses fictional job listings and needs only a Groq key.
- **Live search** uses JSearch on RapidAPI. For Streamlit, set `JOB_SEARCH_MODE=live` and `RAPIDAPI_KEY` in the environment. For Colab, use the optional live search lines in Step 9. Set `JSEARCH_COUNTRY` to change the default market from Egypt.
- **CV and interview drafts** should be checked against the original inputs. Streamlit includes a model-based evidence check, which can miss unsupported details. Use sample CV data in the demo, since Groq processes the text sent to the model.

## Repository files

| File | Purpose |
|---|---|
| [`AI_Career_Assistant.ipynb`](AI_Career_Assistant.ipynb) | Task walkthrough, examples, and optional Gradio preview |
| [`workflow.py`](workflow.py) | Task planning, routing, specialist tools, and draft review |
| [`app.py`](app.py) | Optional Streamlit interface |
| [`requirements.txt`](requirements.txt) | Python dependencies for Streamlit |
