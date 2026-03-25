"""Book Finder CLI — search 20M+ books using Open Library API."""
import requests
import sys

BASE = "https://openlibrary.org"


def search_books(query, limit=10):
    r = requests.get(f"{BASE}/search.json", params={"q": query, "limit": limit}, timeout=15)
    r.raise_for_status()
    docs = r.json().get("docs", [])
    results = []
    for doc in docs:
        results.append({
            "title": doc.get("title", "Unknown"),
            "author": ", ".join(doc.get("author_name", ["Unknown"])),
            "year": doc.get("first_publish_year", "N/A"),
            "isbn": (doc.get("isbn") or [None])[0],
            "pages": doc.get("number_of_pages_median"),
            "subjects": doc.get("subject", [])[:3],
            "editions": doc.get("edition_count", 0),
        })
    return results


def get_cover_url(isbn, size="M"):
    if isbn:
        return f"https://covers.openlibrary.org/b/isbn/{isbn}-{size}.jpg"
    return None


def display_results(results, query):
    print(f'\n📚 Results for "{query}":\n')
    for i, book in enumerate(results, 1):
        cover = "📖" if book["isbn"] else "📄"
        pages = f", {book['pages']}p" if book['pages'] else ""
        subjects = f" [{', '.join(book['subjects'][:2])}]" if book['subjects'] else ""
        print(f"  {cover} {i}. {book['title']}")
        print(f"     by {book['author']} ({book['year']}{pages})")
        if subjects:
            print(f"     Tags:{subjects}")
        print()


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "python programming"
    results = search_books(query)
    display_results(results, query)
    print(f"  Found {len(results)} results. Data from Open Library (20M+ books)")
