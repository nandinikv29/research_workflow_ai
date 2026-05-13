# Research Workflow AI

A graph-based research workflow system for generating grounded technical reports using retrieval, evidence extraction, synthesis, and report generation.

The workflow is built using LangGraph and structured as a multi-stage pipeline instead of a single LLM prompt.

# Features

- Research planning
- Web retrieval using Tavily
- Evidence extraction
- Multi-stage synthesis
- Human-in-the-loop approval
- Markdown report generation
- Workflow evaluation pipeline


# Workflow

Topic
  |
Planning
  |
Search
  |
Evidence Extraction
  |
Synthesis
  |
Report Generation
  |
Saved Markdown Report

# Project Structure

research_workflow_ai/

├── app/
│   ├── prompts/
│   ├── services/
│   ├── workflows/
│   └── state/
│
├── evaluation/
├── reports/
│
├── requirements.txt
├── README.md
├── SYSTEM_DESIGN.md
├── .gitignore
└── test_graph.py


# Setup

# Clone Repository

git clone <repo_url>

cd research_workflow_ai

# Install Dependencies

pip install -r requirements.txt

# Configure Environment Variables

Create a '.env' file:

GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key

# Run Workflow

python test_graph.py

# Example Output

Generated reports are saved in:

reports/how_transformers_changed_nlp_*******.md

# Evaluation

The project includes a lightweight workflow evaluation pipeline for measuring output quality and workflow reliability.

Evaluation components:
- keyword coverage scoring
- topic alignment validation
- semantic consistency checks
- failure case inspection

Example workflow:

Topic

- Workflow Execution
- Generated Report
- Coverage Evaluation
- Score Analysis

Example output:

How transformers changed NLP → 0.75
Applications of RAG systems → 0.75

Average Score: 0.75

The evaluation pipeline was used to identify semantic failures in early workflow versions, including acronym ambiguity and topic drift.

This enabled iterative prompt and workflow improvements based on measurable output behavior rather than manual inspection alone.

# Current Limitations

- No vector retrieval
- No reranking layer
- Sequential execution
- Limited source filtering
- No inline citation generation
- Retrieval quality depends on external search results

# Tech Stack

- Python
- LangGraph
- LangChain
- Groq
- Tavily Search API

# License

MIT License 

