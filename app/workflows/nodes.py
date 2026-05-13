import json

from app.services.llm_service import llm

from app.services.search_service import (
    web_search
)

from app.services.report_service import (
    save_report
)

from app.prompts.planner_prompt import (
    PLANNER_PROMPT
)

from app.prompts.extraction_prompt import (
    EXTRACTION_PROMPT
)

from app.prompts.synthesis_prompt import (
    SYNTHESIS_PROMPT
)

from app.prompts.report_prompt import (
    REPORT_PROMPT
)


def planning_node(state):

    topic = state["topic"]

    prompt = f"""
{PLANNER_PROMPT}

Research Topic:
{topic}
"""

    response = llm.invoke(prompt)

    content = (
        str(response.content)
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    print("\nPLANNER OUTPUT:\n")
    print(content)

    result = json.loads(content)

    return {
        **state,
        "outline": result["outline"],
            "search_queries": result[
                "search_queries"
            ],
        "status": "planning_complete"
    }


def search_node(state):

    queries = state["search_queries"]

    all_sources = []

    for query in queries:

        results = web_search(query)

        for r in results:

            all_sources.append({
                "query": query,
                "title": r.get("title"),
                "url": r.get("url"),
                "content": r.get("content")
            })

    return {
        **state,
        "sources": all_sources,
        "status": "search_complete"
    }


def extraction_node(state):

    extracted_notes = []

    for source in state["sources"]:

        content = source.get(
            "content",
            ""
        )

        if not content:
            continue

        prompt = f"""
{EXTRACTION_PROMPT}

Content:
{content}
"""

        response = llm.invoke(prompt)

        extracted_notes.append({
            "title": source["title"],
            "url": source["url"],
            "notes": response.content
        })

    return {
        **state,
        "extracted_notes": extracted_notes,
        "status": "extraction_complete"
    }


def synthesis_node(state):

    combined_notes = "\n\n".join(

        [
            f"""
SOURCE: {n['title']}

URL: {n['url']}

EVIDENCE:
{n['notes']}
"""
            for n in state[
                "extracted_notes"
            ]
        ]
    )

    prompt = f"""
{SYNTHESIS_PROMPT}

Notes:
{combined_notes}
"""

    response = llm.invoke(prompt)

    return {
        **state,
        "synthesis": response.content,
        "status": "synthesis_complete"
    }


def report_node(state):

    prompt = f"""
{REPORT_PROMPT}

Synthesis:
{state["synthesis"]}
"""

    response = llm.invoke(prompt)

    report = response.content

    path = save_report(
        state["topic"],
        report
    )

    return {
        **state,
        "final_report": report,
        "report_path": path,
        "status": "report_complete"
    }