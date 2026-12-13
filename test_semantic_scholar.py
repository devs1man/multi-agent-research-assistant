
from backend.app.tools.semantic_scholar import semantic_scholar_search
from backend.app.models.research_paper import ResearchPaper

papers = semantic_scholar_search("protein folding", 5)

print("\nNumber of papers retrieved:", len(papers))

for i, paper in enumerate(papers, start=1):

    print(f"\n--- Paper {i} ---")
    print("Title:", paper.title)
    print("Authors:", paper.authors)
    print("Year:", paper.year)
    print("Source:", paper.source)
    print("Paper ID:", paper.paper_id)

    print("Is ResearchPaper:", isinstance(paper, ResearchPaper))
