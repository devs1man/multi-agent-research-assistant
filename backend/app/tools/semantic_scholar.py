import httpx
from backend.app.models.research_paper import ResearchPaper
BASE_URL = "https://api.semanticscholar.org/graph/v1/paper/search"

def semantic_scholar_search(query: str, max_results: int = 5):
    if not isinstance(query, str):
        raise TypeError("Query must be a string")

    if not query.strip():
        raise ValueError("Search query cannot be empty")

    if isinstance(max_results, bool) or not isinstance(max_results, int):
        raise TypeError("max_results must be an integer")

    if max_results <= 0:
        raise ValueError("max_results must be greater than zero")

    if max_results > 100:
        raise ValueError("max_results must not exceed 100")

    params = {
        "query": query,
        "limit": max_results,
        "fields": "title,abstract,year,authors,url,externalIds"
    }

    response = httpx.get(BASE_URL, params=params, timeout=30)

    response.raise_for_status()

    data = response.json()

    papers = [
        convert_semantic_paper(item)
        for item in data.get("data", [])
    ]

    return papers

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
