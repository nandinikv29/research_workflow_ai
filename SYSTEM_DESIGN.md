

Research Workflow AI is a graph-based research orchestration system for generating technical reports using staged LLM workflows.

Instead of generating reports using a single prompt, the system decomposes research generation into multiple execution stages:

- planning
- retrieval
- evidence extraction
- synthesis
- report generation

The workflow is implemented using LangGraph and operates through a shared workflow state passed between nodes.

# Workflow State

The system uses a shared mutable state object across workflow nodes.

Example:

{
    "topic": "",
    "outline": [],
    "search_queries": [],
    "sources": [],
    "extracted_notes": [],
    "synthesis": "",
    "final_report": "",
    "report_path": "",
    "status": "",
    "errors": []
}

This enables:
- modular node execution
- stateful orchestration
- workflow observability
- easier debugging

# Architecture Components

# Planning Node

- Generate research outline
- Generate focused search queries

## Input
- topic

# Output
- outline
- search_queries

# Purpose
The planning stage converts a broad research topic into:

- structured report sections
- retrieval-focused search queries

This improves downstream retrieval quality and workflow consistency.

# Search Node

- Execute web search queries
- Retrieve external research sources

# Input
- search_queries

# Output
- sources

# Purpose
The search stage retrieves external information using the Tavily Search API.

Each retrieved source contains:

- title
- URL
- extracted content

This allows the workflow to use external information instead of relying entirely on model memory.

# Extraction Node

- Extract factual evidence
- Compress large source content
- Preserve important technical insights

# Input
- sources

# Output
- extracted_notes

# Purpose
The extraction stage transforms noisy retrieval content into smaller evidence blocks suitable for synthesis.

This reduces:

- irrelevant information
- prompt overload
- synthesis instability

# Synthesis Node

- Merge extracted evidence
- Produce coherent research synthesis
- Preserve source grounding

# Input
- extracted_notes

# Output
- synthesis

# Purpose
The synthesis stage combines evidence from multiple retrieved sources into a unified research summary.

The workflow preserves source titles, URLs and extracted evidence during synthesis to improve grounding quality.

# Report Node

- Generate final research report
- Save report as markdown

# Input
- synthesis

# Output
- final_report
- report_path

# Purpose
The report stage converts synthesized research into a structured markdown report suitable for review and export.

Generated reports are saved in reports/

# Human-in-the-Loop Execution

The workflow includes a manual approval checkpoint after planning.

Planning
    |
Human Approval
    |
Search + Remaining Execution

This allows users to inspect generated outlines, review search queries and stop poor workflow plans early before expensive downstream execution begins.

# Evaluation Pipeline

The evaluation system was used to identify:

- acronym ambiguity
- retrieval drift
- topic misalignment

during workflow development.

# Design Decisions

# Multi-Stage Workflow

The system uses staged execution instead of direct prompting.

Instead of Topic - Final Report, the workflow uses:

> Topic
> Planning
> Retrieval
> Extraction
> Synthesis
> Report

# Advantages
- modular execution
- easier debugging
- better controllability
- workflow observability
- improved retrieval grounding

# Shared State Architecture

Each node updates a common workflow state object.

# Advantages
- transparent data flow
- simple orchestration
- modular node design

# Tradeoffs
- schema consistency must be maintained manually
- no strict type enforcement

#  Retrieval-Based Generation

The system retrieves external information before synthesis.

# Advantages
- fresher information
- reduced hallucination risk
- grounded report generation

# Limitations
- retrieval quality varies
- noisy sources can affect synthesis quality

# Current Limitations

# Retrieval Quality

The workflow currently lacks:
- reranking
- deduplication
- source authority filtering

Weak retrieval can reduce synthesis quality.

# Sequential Execution

All workflow stages execute sequentially.

This increases:
- latency
- execution time
- token usage

# Citation Precision

The workflow preserves source references during synthesis but does not yet generate inline citations for individual claims.

# Lightweight Evaluation

Current evaluation is workflow-oriented rather than benchmark-grade.

The system does not yet include:
- factual verification
- automated hallucination scoring
- retrieval precision benchmarking

