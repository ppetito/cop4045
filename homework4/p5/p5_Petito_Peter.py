# File: p5_Petito_Peter.py
# Project: COP 4045 Homework 4 - Problem 5
# Created by Peter Petito on 12/02/2026

"""Flask app for collecting and displaying comments."""

import csv
import os
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "cop4045-homework4-problem5")

COMMENTS_FILE = os.path.join(os.path.dirname(__file__), "comments.csv")
COMMENT_FIELDS = ["author", "date_time", "hashtags", "comment"]


def load_comments():
    """Return saved comments in reverse chronological insertion order."""
    if not os.path.exists(COMMENTS_FILE):
        return []

    with open(COMMENTS_FILE, "r", newline="", encoding="utf-8") as csv_file:
        return list(csv.DictReader(csv_file))


def save_comment(author, hashtags, comment):
    """Append a comment record to the CSV file."""
    file_exists = os.path.exists(COMMENTS_FILE)
    with open(COMMENTS_FILE, "a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=COMMENT_FIELDS)
        if not file_exists or os.path.getsize(COMMENTS_FILE) == 0:
            writer.writeheader()
        writer.writerow({
            "author": author,
            "date_time": datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z"),
            "hashtags": hashtags,
            "comment": comment,
        })


@app.route("/", methods=["GET", "POST"])
def index():
    """Display the comment form and all saved comments."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        hashtags = request.form.get("hashtags", "").strip()
        comment = request.form.get("comment", "").strip()

        if username:
            session["username"] = username
        if comment:
            save_comment(session.get("username", "Guest"), hashtags, comment)
        return redirect(url_for("index"))

    return render_template(
        "index.html",
        username=session.get("username", ""),
        comments=reversed(load_comments()),
    )


@app.route("/search")
def search():
    """Show comments matching the requested text and author."""
    search_text = request.args.get("search_text", "").strip()
    author = request.args.get("author", "").strip()
    search_text_folded = search_text.casefold()
    author_folded = author.casefold()

    matching_comments = [
        saved_comment
        for saved_comment in reversed(load_comments())
        if (
            not search_text_folded
            or search_text_folded in saved_comment["comment"].casefold()
            or search_text_folded in saved_comment["hashtags"].casefold()
        )
        and (
            not author_folded
            or author_folded in saved_comment["author"].casefold()
        )
    ]
    return render_template(
        "search.html",
        comments=matching_comments,
        search_text=search_text,
        author=author,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)