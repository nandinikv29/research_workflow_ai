from datetime import datetime

from pathlib import Path


REPORTS_DIR = Path(
    "reports"
)


REPORTS_DIR.mkdir(
    exist_ok=True
)


def save_report(topic, report):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    safe_topic = (
        topic.lower()
        .replace(" ", "_")
    )

    filename = (
        f"{safe_topic}_{timestamp}.md"
    )

    filepath = (
        REPORTS_DIR / filename
    )

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(report)

    return str(filepath)