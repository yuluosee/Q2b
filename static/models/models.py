from typing import List, Optional
from pymongo import MongoClient
from books import all_books as initial_books

# --- MongoDB setup ---
try:
    client = MongoClient("mongodb://localhost:27017/")  # adjust if needed
    db = client['sg_library']
    book_collection = db['books']
    print("MongoDB connection successful.")
except Exception as e:
    print(f"MongoDB connection failed: {e}")


class Book:
    def __init__(self, title: str, authors: List[str], genres: Optional[List[str]] = None,
                 url: str = "", description: Optional[List[str]] = None, pages: int = 0,
                 available: int = 0, copies: int = 1, category: str = "Unknown"):
        self.title = title
        self.authors = authors
        self.genres = genres or []
        self.url = url
        self.description = description or []
        self.pages = pages
        self.available = available
        self.copies = copies
        self.category = category

    def to_dict(self) -> dict:
        """Convert Book instance to dictionary for MongoDB."""
        return {
            "title": self.title,
            "authors": self.authors,
            "genres": self.genres,
            "url": self.url,
            "description": self.description,
            "pages": self.pages,
            "available": self.available,
            "copies": self.copies,
            "category": self.category
        }

    @classmethod
    def initialize_collection(cls):
        """Populate MongoDB with initial books if empty."""
        if book_collection.count_documents({}) == 0:
            books_to_insert = []
            for book in initial_books:
                try:
                    b = cls(
                        title=book.get('title', "Untitled"),
                        authors=book.get('authors', []),
                        genres=book.get('genres', []),
                        url=book.get('url', ""),
                        description=book.get('description', []),
                        pages=book.get('pages', 0),
                        available=book.get('available', book.get('copies', 1)),
                        copies=book.get('copies', 1),
                        category=book.get('category', "Unknown")
                    )
                    books_to_insert.append(b.to_dict())
                except Exception as e:
                    print(f"Failed to process book: {book.get('title','Unknown')} - {e}")
            if books_to_insert:
                book_collection.insert_many(books_to_insert)
                print(f"Inserted {len(books_to_insert)} books into MongoDB.")

    @classmethod
    def get_all(cls, category: Optional[str] = None) -> List[dict]:
        """Retrieve all books, optionally filtering by category."""
        query = {}
        if category and category != "All":
            query["category"] = category  # match category exactly
        books = list(book_collection.find(query, {"_id": 0}))
        return books


    @classmethod
    def get_by_title(cls, title: str) -> Optional[dict]:
        """Retrieve a single book by its title."""
        return book_collection.find_one({'title': title}, {'_id': 0})
