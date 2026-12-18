from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# "Database" — list of dicts (allowed by the assignment)
books = [
    {"id": 1, "title": "Война и мир", "author": "Лев Толстой", "year": 1869},
    {"id": 2, "title": "Преступление и наказание", "author": "Фёдор Достоевский", "year": 1866},
    {"id": 3, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "year": 1967},
]
next_id = 4


def find_book(book_id):
    for b in books:
        if b["id"] == book_id:
            return b
    return None


# ---------- READ (list) + SEARCH ----------
@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    if query:
        result = [b for b in books if query.lower() in b["title"].lower()]
    else:
        result = books
    return render_template("index.html", books=result, query=query)


# ---------- READ (one item) ----------
@app.route("/books/<int:book_id>")
def book_detail(book_id):
    book = find_book(book_id)
    if not book:
        return "Not found", 404
    return render_template("detail.html", book=book)


# ---------- CREATE (separate template) ----------
@app.route("/books/add", methods=["GET", "POST"])
def add_book():
    global next_id
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        year = request.form.get("year", "").strip()
        if title:
            books.append({
                "id": next_id,
                "title": title,
                "author": author,
                "year": int(year) if year.isdigit() else None,
            })
            next_id += 1
            return redirect(url_for("index"))
    return render_template("add.html")


# ---------- UPDATE ----------
@app.route("/books/<int:book_id>/edit", methods=["GET", "POST"])
def edit_book(book_id):
    book = find_book(book_id)
    if not book:
        return "Not found", 404
    if request.method == "POST":
        book["title"] = request.form.get("title", book["title"]).strip()
        book["author"] = request.form.get("author", book["author"]).strip()
        year = request.form.get("year", "").strip()
        if year.isdigit():
            book["year"] = int(year)
        return redirect(url_for("book_detail", book_id=book_id))
    return render_template("edit.html", book=book)


# ---------- DELETE ----------
@app.route("/books/<int:book_id>/delete", methods=["POST"])
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)