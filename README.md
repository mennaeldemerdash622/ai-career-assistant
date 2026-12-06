# AI Career Assistant

<p align="center">
  <strong>One career assistant. Two multi-agent architectures.</strong><br/>
  Explore job opportunities, prepare application materials, and practice for interviews.
</p>

<p align="center">
  <a href="Supervisor/README.md">Supervisor Architecture</a> ·
  <a href="Swarm/README.md">Swarm Architecture</a>
</p>

---

## Project overview

AI Career Assistant supports three career tasks:

- **Job discovery:** search for roles and shortlist them by location and skills.
- **Application preparation:** compare a CV with a job description, tailor CV bullets, and draft a cover letter.
- **Interview practice:** generate role-specific questions and review practice answers.

This repository contains two implementations of the same use case, using different multi-agent orchestration patterns.

## Choose an architecture

| | Supervisor | Swarm |
|---|---|---|
| Orchestration | A central supervisor plans, routes, and collects specialist work | Specialist agents transfer control through handoffs |
| Control model | Centralized | Decentralized |
| Main concept | Plan and synthesize | Collaborate through agent handoffs |
| Documentation | [Supervisor README](Supervisor/README.md) | [Swarm README](Swarm/README.md) |
| Notebook | [Supervisor notebook](Supervisor/AI_Career_Assistant.ipynb) | [Swarm notebook](Swarm/AI_Career_Assistant_Swarm.ipynb) |

## Shared specialist capabilities

| Specialist | Responsibilities | Tools |
|---|---|---|
| Job Search Agent | Search and shortlist jobs | `search_jobs`, `shortlist_jobs` |
| Application Agent | CV analysis, CV bullet rewriting, cover letters | `analyze_cv`, `tailor_cv_bullets`, `write_cover_letter` |
| Interview Agent | Interview questions and answer feedback | `generate_interview_questions`, `review_interview_answer` |

The routing behavior differs by architecture. Read the corresponding folder README before running a notebook.

## Repository structure

```text
ai-career-assistant/
├── README.md
├── .gitignore
├── Supervisor/
│   ├── README.md
│   ├── AI_Career_Assistant.ipynb
│   ├── workflow.py
│   ├── app.py
│   └── requirements.txt
└── Swarm/
    ├── README.md
    └── AI_Career_Assistant_Swarm.ipynb
```

## Getting started

1. Choose the **Supervisor** or **Swarm** implementation.
2. Open its README for architecture details and setup instructions.
3. Open the corresponding notebook in GitHub or Google Colab.
4. Run the setup cells in order and follow the model/provider configuration in that notebook.
5. Inspect the execution trace to verify tool calls, tool results, and handoffs.

## Demo data and validation

- Demo job listings are fictional and should not be treated as real vacancies.
- Candidate CV and cover-letter content should be grounded only in information provided by the candidate.
- A tool call is confirmed successful only when its corresponding tool result is present in the execution trace.
- Runtime behavior depends on the model provider, rate limits, and available Colab resources.

## Documentation

- [Supervisor architecture and run guide](Supervisor/README.md)
- [Swarm architecture and run guide](Swarm/README.md)
