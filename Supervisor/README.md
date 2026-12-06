# Supervisor Architecture

The Supervisor implementation uses a central coordinator to interpret a career request, create a structured task plan, dispatch work to specialist agents, and collect their results.

## Architecture

```mermaid
flowchart LR
    U(["User request"]) --> S["Supervisor\nPlan + route + synthesize"]
    S --> J["Job Search Agent\nsearch + shortlist"]
    S --> A["Application Agent\nCV + cover letter"]
    S --> I["Interview Agent\nquestions + answer review"]
    J --> S
    A --> S
    I --> S
    S --> R(["Consolidated response"])

    classDef supervisor fill:#32180f,stroke:#ff8a00,color:#fff,stroke-width:2px;
    classDef agent fill:#241b19,stroke:#ffc247,color:#fff;
    classDef endpoint fill:#1b1b22,stroke:#ff563f,color:#fff;
    class S supervisor;
    class J,A,I agent;
    class U,R endpoint;
```

The supervisor is the orchestration component in this architecture. The specialist agents own their domain tools; the supervisor decides which requested work should run and combines the results.

## Specialist agents and tools

| Agent | Tools | Responsibility |
|---|---|---|
| Job Search Agent | `search_jobs`, `shortlist_jobs` | Find listings and rank them against the user's preferences |
| Application Agent | `analyze_cv`, `tailor_cv_bullets`, `write_cover_letter` | Compare candidate evidence with a job description and prepare application materials |
| Interview Agent | `generate_interview_questions`, `review_interview_answer` | Prepare interview questions and provide feedback on practice answers |

## Run the notebook

1. Open [`AI_Career_Assistant.ipynb`](AI_Career_Assistant.ipynb) in GitHub or [Google Colab](https://colab.research.google.com/github/mennaeldemerdash622/ai-career-assistant/blob/main/Supervisor/AI_Career_Assistant.ipynb).
2. Follow the notebook's setup section and configure the model/provider credentials it requests. Never commit API keys.
3. Run the cells from top to bottom.
4. Run the full-workflow example and inspect the execution trace.
5. If you launch the optional Gradio interface, treat its public share URL as temporary.

## Run the Streamlit app

From the repository root, install the Supervisor dependencies and launch the app:

```bash
python -m pip install -r Supervisor/requirements.txt
streamlit run Supervisor/app.py
```

Set `GROQ_API_KEY` in your environment or Streamlit Secrets before submitting a request. The app uses fictional demo job listings by default. For live job search, configure `RAPIDAPI_KEY` and set `JOB_SEARCH_MODE=live`. Never commit API keys or candidate personal data.

## Validation notes

Use the notebook's own trace and tool results as the source of truth. A tool should be marked successful only when its corresponding tool result is present. Do not treat a generated summary alone as proof that every specialist tool completed.

## Related implementation

Return to the [main project README](../README.md) or compare with the [Swarm architecture](../Swarm/README.md).
