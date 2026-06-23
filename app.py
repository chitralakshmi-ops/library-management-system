from flask import Flask, render_template, request, redirect, url_for
from library import Book, add_book, search_book, checkout_book, return_book, save_library, load_library

app = Flask(__name__)
library = load_library()

@app.route("/")
def home():
    return render_template("index.html", books=library)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        isbn = request.form["isbn"]
        add_book(library, title, author, isbn)
        save_library(library)
        return redirect(url_for("home"))
    return render_template("add.html")

@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    message = ""
    if request.method == "POST":
        title = request.form["title"]
        book = search_book(library, title)
        if book is None:
            message = "Book not found."
        elif book.is_checked_out:
            message = f"'{book.title}' is already checked out."
        else:
            checkout_book(library, title)
            save_library(library)
            message = f"'{book.title}' checked out successfully."
    return render_template("checkout.html", message=message)

@app.route("/return", methods=["GET", "POST"])
def return_book_view():
    message = ""
    if request.method == "POST":
        title = request.form["title"]
        book = search_book(library, title)
        if book is None:
            message = "Book not found."
        elif not book.is_checked_out:
            message = f"'{book.title}' was not checked out."
        else:
            from library import return_book
            return_book(library, title)
            save_library(library)
            message = f"'{book.title}' returned successfully."
    return render_template("return.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)