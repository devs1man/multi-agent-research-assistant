from backend.app.tools.semantic_scholar import convert_semantic_paper
from backend.app.models.research_paper import ResearchPaper


sample_data = {
    "paperId": "abc123",
    "title": "Protein Folding",
    "abstract": "Study of protein folding",
    "year": 2025,
    "authors": [
        {"name": "John Smith"},
        {"name": "Jane Doe"}
    ],
    "url": "https://example.com/paper",
    "externalIds": {
        "DOI": "10.1234/example"
    }
}

paper = convert_semantic_paper(sample_data)

print(paper)
print("\nTitle:", paper.title)
print("Authors:", paper.authors)
print("Year:", paper.year)
print("Source:", paper.source)
print("DOI:", paper.doi)

print("\nIs ResearchPaper:", isinstance(paper, ResearchPaper))