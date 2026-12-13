from backend.app.tools.arxiv_search import arxiv_search
from backend.app.models.research_paper import ResearchPaper

papers = arxiv_search("protein chemistry", 5)

print("Number of papers:", len(papers))

for paper in papers:
    print("\nTitle:", paper.title)
    print("Abstract:", paper.abstract[:150])
    print("Source:", paper.source)
    print("Type:", type(paper))
    print("Is ResearchPaper:", isinstance(paper, ResearchPaper))