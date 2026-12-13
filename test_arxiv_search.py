from backend.app.tools.arxiv_search import arxiv_search

# Test 1: Valid input
print("\nTEST 1: Valid input")
try:
    papers = arxiv_search("protein chemistry", 5)
    print("Number of papers:", len(papers))
    print("First paper:", papers[0]["title"] if papers else "No results")

except Exception as e:
    print(type(e).__name__, e)


# Test 2: Boolean input
print("\nTEST 2: Boolean input")
try:
    arxiv_search("protein chemistry", True)
except Exception as e:
    print(type(e).__name__, e)


# Test 3: Zero
print("\nTEST 3: Zero")
try:
    arxiv_search("protein chemistry", 0)
except Exception as e:
    print(type(e).__name__, e)


# Test 4: More than 100
print("\nTEST 4: More than 100")
try:
    arxiv_search("protein chemistry", 101)
except Exception as e:
    print(type(e).__name__, e)


# Test 5: Maximum allowed
print("\nTEST 5: Maximum allowed")
try:
    papers = arxiv_search("protein chemistry", 100)
    print("Number of papers:", len(papers))
except Exception as e:
    print(type(e).__name__, e)