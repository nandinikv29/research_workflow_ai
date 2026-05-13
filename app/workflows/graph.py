from langgraph.graph import (
    StateGraph,
    END
)

from app.workflows.nodes import (
    planning_node,
    search_node,
    extraction_node,
    synthesis_node,
    report_node
)


workflow = StateGraph(dict)


workflow.add_node(
    "planning",
    planning_node
)

workflow.add_node(
    "search",
    search_node
)

workflow.add_node(
    "extraction",
    extraction_node
)

workflow.add_node(
    "synthesis",
    synthesis_node
)

workflow.add_node(
    "report",
    report_node
)


workflow.set_entry_point(
    "planning"
)

workflow.add_edge(
    "planning",
    "search"
)

workflow.add_edge(
    "search",
    "extraction"
)

workflow.add_edge(
    "extraction",
    "synthesis"
)

workflow.add_edge(
    "synthesis",
    "report"
)

workflow.add_edge(
    "report",
    END
)

graph = workflow.compile()