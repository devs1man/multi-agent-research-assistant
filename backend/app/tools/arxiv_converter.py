from backend.app.models.research_paper import ResearchPaper
from datetime import datetime


def convert_arxiv_paper(data: dict) -> ResearchPaper:

    published_date = datetime.fromisoformat(
         data["published"].replace("Z", "+00:00")
    )

    paper = ResearchPaper(
        paper_id=data["id"],
        title=data["title"],
        abstract=data.get("summary") or "summary unavailable",
        authors=[
            author["name"]
            for author in data.get("authors", [])
            if author.get("name")
        ],
        year=published_date.year,
        published_date=published_date,
        source="arxiv",
        url=data.get("id"),
        doi=data.get("doi")
    )

    return paper