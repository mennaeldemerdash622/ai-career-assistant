# AI Career Assistant

A multi-agent assistant for students, graduates, and job seekers. It helps find and shortlist openings, prepare a CV and cover letter, and practice for interviews. It uses LangGraph and Groq’s `openai/gpt-oss-120b`.

## Architecture

The supervisor extracts a structured plan from the request. LangGraph routes each task to its specialist, passes earlier results to dependent tasks, and reports missing inputs. A request for interview questions runs only the interview tool.

| Specialist | Tools |
|---|---|
| Job search | `search_jobs`, `shortlist_jobs` |
| Application | `analyze_cv`, `tailor_cv_bullets`, `write_cover_letter` |
| Interview | `generate_interview_questions`, `review_interview_answer` |

## Run in Google Colab

1. Download [AI_Career_Assistant.ipynb](AI_Career_Assistant.ipynb) and open it in Google Colab.
2. Set `GROQ_API_KEY` in Colab Secrets with notebook access enabled, or enter it in the notebook’s hidden prompt.
3. Run the setup and workflow cells in order. Step 8 includes a complete workflow and an interview-only request. Step 9 checks missing inputs.

## Preview in Colab

After the workflow cells, run the optional Gradio install and launch cells at the end of the notebook. Open the temporary share link printed by Colab. Keep the Colab session running while you use the demo.

## Run the Streamlit demo locally

Use Python 3.11 or 3.12. Set `GROQ_API_KEY` in your environment or a local `.streamlit/secrets.toml` file, then run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Select **Interview example** or **Full workflow example**, then click **Run**. Open **Execution trace** to see which tools returned results.

## Demo data and validation

Job search defaults to fictional listings. Use sample CV data because Groq processes the request. The web demo runs a model-based evidence check on personal drafts. Review generated CV and interview drafts against your source text before using them.

| Example | What to check |
|---|---|
| Full workflow | Three specialists, seven tool results, and the selected listing used for CV tailoring |
| Interview questions only | Only `generate_interview_questions` runs |
| CV review without a CV or job description | The response identifies the missing inputs |

Optional live search uses JSearch. Set `JOB_SEARCH_MODE=live` and supply `RAPIDAPI_KEY` in the environment for the web app. In Colab, use the optional live search cell. Egypt is the default search market and can be changed with `JSEARCH_COUNTRY`.

## Project files

- `AI_Career_Assistant.ipynb` — Colab walkthrough and example requests
- `workflow.py` — model, tools, task planning, and routing
- `app.py` — Streamlit demo interface
- `requirements.txt` — dependencies for the web app
