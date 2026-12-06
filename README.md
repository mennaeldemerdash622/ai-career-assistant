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

AI Career Assistant is a multi-agent application for three career-support tasks:

- **Job discovery:** find and rank roles by location and skills.
- **Application preparation:** compare a CV with a job description, rewrite evidence-based CV bullets, and draft a cover letter.
- **Interview practice:** generate role-specific questions and review a candidate's practice answers.

This repository contains two implementations of the same career-assistant use case. They are presented separately because they use different orchestration patterns.

## Choose an architecture

| | Supervisor | Swarm |
|---|---|---|
| Orchestration | A central supervisor plans and routes tasks to specialists | Specialist agents hand off control directly to one another |
| Control | Centralized task planning and result collection | Decentralized, active-agent handoffs with shared conversation state |
| Best to explore | Structured planning and controlled task execution | Agent autonomy and agent-to-agent handoffs |
| Documentation | [Supervisor README](Supervisor/README.md) | [Swarm README](Swarm/README.md) |
| Notebook | [Open Supervisor notebook](Supervisor/AI_Career_Assistant.ipynb) | [Open Swarm notebook](Swarm/AI_Career_Assistant_Swarm.ipynb) |

## Shared specialist capabilities

| Specialist | Responsibilities | Tools |
|---|---|---|
| Job Search Agent | Search and shortlist jobs | `search_jobs`, `shortlist_jobs` |
| Application Agent | CV analysis, CV bullet rewriting, cover letters | `analyze_cv`, `tailor_cv_bullets`, `write_cover_letter` |
| Interview Agent | Interview questions and answer feedback | `generate_interview_questions`, `review_interview_answer` |

The exact routing and execution behavior depends on the selected architecture. See the architecture-specific README before running a notebook.

## Repository structure

```text
ai-career-assistant/
├── README.md
├── Supervisor/
│   ├── README.md
│   └── AI_Career_Assistant.ipynb
├── Swarm/
│   ├── README.md
│   └── AI_Career_Assistant_Swarm.ipynb
├── workflow.py
├── app.py
└── requirements.txt
```

The root-level `workflow.py`, `app.py`, and `requirements.txt` are retained from the existing project. Their setup may differ from the Colab notebooks; follow the instructions in the relevant architecture README.

## Getting started

1. Choose **Supervisor** or **Swarm**.
2. Open that folder's README.
3. Open its notebook in Google Colab or download it from GitHub.
4. Run the setup cells in order and follow the notebook's model/provider configuration.
5. Use the notebook's execution trace to verify tool calls and handoffs.

## Evidence and demo-data policy

- Demo job listings may be fictional; the notebook should label them clearly.
- Candidate-facing CV and cover-letter content must be based only on information supplied by the candidate.
- A successful tool call should be verified from its actual tool result, not inferred from a polished final response.
- Runtime behavior depends on the selected model, provider limits, and the available Colab resources.

## Documentation map

- [Supervisor architecture and run guide](Supervisor/README.md)
- [Swarm architecture and run guide](Swarm/README.md)
