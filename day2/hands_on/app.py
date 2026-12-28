from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("home.html")


# About page
@app.route("/about")
def about():
    return render_template("about.html")


# A route with a value in the URL, for example /hello/Rahul
@app.route("/hello/<name>")
def hello(name):
    return f"Hello, {name}! Welcome to the Student Help Desk."


# Only numbers are allowed here, for example /tickets/5
@app.route("/tickets/<int:ticket_id>")
def ticket_details(ticket_id):
    return f"This is the page for ticket TKT-{ticket_id}"


# This route does not show a page. It sends the user to the About page.
@app.route("/help")
def help_page():
    return redirect(url_for("about"))


if __name__ == "__main__":
    app.run(debug=True)
