from backend.app.models.research_paper import ResearchPaper


def convert_semantic_paper(data: dict) -> ResearchPaper:

    paper = ResearchPaper(
        paper_id=data["paperId"],
        title=data["title"],
        abstract=data.get("abstract") or "Abstract unavailable",
        authors=[
            author["name"]
            for author in data.get("authors", [])
            if author.get("name")
        ],
        year=data.get("year"),
        source="semantic_scholar",
        url=data.get("url"),
        doi=data.get("externalIds", {}).get("DOI")
    )

    return paper
