from app.workflows.nodes import (
    planning_node,
    search_node,
    extraction_node,
    synthesis_node,
    report_node
)


state = {
    "topic": (
        "How transformers changed NLP"
    ),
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


# Planning
state = planning_node(state)

print("\nGenerated Outline:\n")

for section in state["outline"]:

    print("-", section)


print("\nSearch Queries:\n")

for query in state[
    "search_queries"
]:

    print("-", query)


approve = input(
    "\nApprove plan? (yes/no): "
)


if approve.lower() != "yes":

    print("\nWorkflow stopped")

    exit()


print("\nSearching sources....\n")

state = search_node(state)


print("\nExtracting evidence....\n")

state = extraction_node(state)


print("\nSynthesizing research...\n")

state = synthesis_node(state)


print("\nGenerating final report...\n")

state = report_node(state)


print("\nReport saved to:\n")

print(
    state["report_path"]
)