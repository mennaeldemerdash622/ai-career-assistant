# Swarm Architecture

The Swarm implementation uses three specialist agents that share conversation state and transfer control through explicit handoff tools. There is **no central Supervisor agent** in this architecture.

## Architecture

```mermaid
flowchart LR
    U(["User request"]) --> J["Job Search Agent"]
    J --> T1["search_jobs"]
    T1 --> T2["shortlist_jobs"]
    J -->|"handoff when requested"| A["Application Agent"]
    A --> T3["analyze_cv"]
    T3 --> T4["tailor_cv_bullets"]
    T4 --> T5["write_cover_letter"]
    A -->|"handoff when requested"| I["Interview Agent"]
    I --> T6["generate_interview_questions"]
    T6 --> T7["review_interview_answer"]
    I --> R(["Final response"])

    classDef agent fill:#241b19,stroke:#ffc247,color:#fff,stroke-width:2px;
    classDef tool fill:#32180f,stroke:#ff8a00,color:#fff;
    classDef endpoint fill:#1b1b22,stroke:#ff563f,color:#fff;
    class J,A,I agent;
    class T1,T2,T3,T4,T5,T6,T7 tool;
    class U,R endpoint;
```

The notebook defines one-way handoffs for the full career workflow:

1. **Job Search Agent** owns job discovery and ranking.
2. **Application Agent** owns CV analysis, CV bullet rewriting, and cover-letter drafting.
3. **Interview Agent** owns interview-question generation and practice-answer review, then finishes the request.

The Gradio/Colab entry point selects the starting specialist from the user's request (Job Search, Application, or Interview) using a lightweight deterministic intent check. This is routing at the application entry point, not a Supervisor agent. For multi-stage requests, the existing one-way handoffs continue the workflow: Job Search → Application → Interview. If a request mentions more than one task area, the starting point follows that order.

## Agents and tools

| Agent | Tools |
|---|---|
| Job Search Agent | `search_jobs`, `shortlist_jobs` |
| Application Agent | `analyze_cv`, `tailor_cv_bullets`, `write_cover_letter` |
| Interview Agent | `generate_interview_questions`, `review_interview_answer` |

## Technology

The supplied notebook uses:

- Python and Google Colab
- LangChain agents
- LangGraph and `langgraph-swarm`
- Ollama with the `qwen2.5:3b` model
- Gradio for the chat interface
- `InMemorySaver` for conversation checkpoints during the active runtime

## Run the notebook

1. Open [`AI_Career_Assistant_Swarm.ipynb`](AI_Career_Assistant_Swarm.ipynb) in GitHub or [Google Colab](https://colab.research.google.com/github/mennaeldemerdash622/ai-career-assistant/blob/main/Swarm/AI_Career_Assistant_Swarm.ipynb).
2. Run the installation and Ollama setup cells in order.
3. Confirm the selected Ollama model is available and the model connection check succeeds.
4. Run the remaining cells from top to bottom.
5. Launch Gradio and submit a request.
6. Inspect the Colab trace for the tool calls, corresponding tool results, handoffs, and final assistant response.

The notebook's `RUN_NOTEBOOK_TESTS = False` setting keeps optional sample tests from running during `Run All`; the full integration request is submitted through Gradio as described in the notebook.

## Important limitations

- Live job search requires the RapidAPI/JSearch configuration described in the notebook. Demo listings are fictional and intended for testing.
- `InMemorySaver` retains conversation state only while the Colab runtime remains alive; it is not durable storage across runtime restarts.
- Ollama runs inside the active Colab runtime. Runtime resets stop the server and may remove downloaded model files.
- The trace is the evidence for execution. A tool call without its matching tool result is not proof of successful completion.
- This notebook has been inspected statically; this README does not claim a fresh end-to-end runtime test.

## Compare architectures

- [Supervisor architecture](../Supervisor/README.md)
- [Main project README](../README.md)
