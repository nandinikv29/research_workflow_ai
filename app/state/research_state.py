from typing import TypedDict, List


class ResearchState(TypedDict):

    topic: str

    outline: List[str]

    search_queries: List[str]

    sources: List[str]

    extracted_notes: List[str]

    synthesis: str

    report_path: str

    final_report: str

    status: str

    errors: List[str]