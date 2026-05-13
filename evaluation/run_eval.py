
from evaluation.eval_dataset import (
    EVAL_SET
)

from evaluation.metrics import (
    keyword_coverage,
    section_coverage,
    citation_presence,
    hallucination_risk
)

from evaluation.llm_judge import (
    llm_evaluate
)

from app.workflows.graph import (
    graph
)


all_scores = []


for item in EVAL_SET:

    state = {
        "topic": item["topic"],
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

    result = graph.invoke(state)

    report = result[
        "final_report"
    ]

    concept_score = keyword_coverage(
        report,
        item[
            "expected_concepts"
        ]
    )

    structure_score = section_coverage(
        report,
        item[
            "required_sections"
        ]
    )

    citation_score = citation_presence(
        report
    )

    hallucination_score = hallucination_risk(
        report
    )

    print(
        f"TOPIC: {item['topic']}"
    )

    print(
        f"Concept Coverage: {round(concept_score, 2)}"
    )

    print(
        f"Structure Score: {round(structure_score, 2)}"
    )

    print(
        f"Citation Score: {round(citation_score, 2)}"
    )

    print(
        f"Hallucination Safety: {round(hallucination_score, 2)}"
    )

    print("\nLLM Judge:\n")

    print(
        llm_evaluate(report)
    )

    final_score = (
        concept_score +
        structure_score +
        citation_score +
        hallucination_score
    ) / 4

    all_scores.append(final_score)


print(
    f"Average Evaluation Score: {round(sum(all_scores) / len(all_scores), 2)}"
)