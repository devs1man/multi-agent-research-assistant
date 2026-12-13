from backend.app.models.research_paper import ResearchPaper

paper = ResearchPaper(
    paper_id="12345",
    title="Protein Structure and Function",
    abstract="This paper explores protein structure.",
    authors=["John Smith", "Jane Doe"],
    published_date="2025-01-15T10:00:00",
    source="arxiv",
    url="https://arxiv.org/abs/12345"
)

print(paper)
print(paper.title)
print(type(paper.published_date))