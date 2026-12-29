"""
Formula 1 Race Intelligence - Flask web application
---------------------------------------------------
Serves a single-page website that embeds the interactive Tableau Public
dashboard and the 9-scene Tableau story.

Run locally:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""

from flask import Flask, redirect, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


# Short links that jump to a section of the page
@app.route("/dashboard")
def dashboard():
    return redirect("/#dashboard")


@app.route("/story")
def story():
    return redirect("/#story")


@app.errorhandler(404)
def page_not_found(error):
    return "404 - Page not found", 404


if __name__ == "__main__":
    app.run(debug=True)
