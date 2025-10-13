from flask import Flask, render_template, request
from static.models.models import Book

app = Flask(__name__)

# Initialize MongoDB collection with initial books if empty
Book.initialize_collection()


@app.route('/')
def index():
    """Book Titles page with optional category filter."""
    category = request.args.get("category", "All")
    books = Book.get_all(category=category)  # retrieve from MongoDB
    num_titles = len(books)
    return render_template(
        "index.html",
        all_books=books,         
        num_titles=num_titles,
        selected_category=category
    )


@app.route('/book/<title>')
def book_details(title):
    """Book Details page."""
    book = Book.get_by_title(title)  # retrieve from MongoDB
    if not book:
        return "Book not found", 404
    return render_template("book_details.html", book=book)


if __name__ == '__main__':
    app.run(debug=True)
