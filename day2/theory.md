# Day 2: Flask Basics

## What is Flask?

Flask is a Python library that turns Python functions into web pages.

You write a normal Python function. Flask runs it when someone opens a URL in the browser, and sends whatever the function returns back to the browser.

## Request and response

Every time you open a page:

1. The browser sends a **request** to Flask: "Give me the page `/about`".
2. Flask finds the function for `/about` and runs it.
3. The function returns something, for example some text or an HTML page.
4. Flask sends it back to the browser. This is the **response**.

```
Browser                         Flask
   |                              |
   |--- request: /about --------->|
   |                              |  runs about()
   |<-- response: About page -----|
   |                              |
```

## Parts of a URL

```
http://127.0.0.1:5000/about
```

| Part | Meaning |
|------|---------|
| `http://` | How the browser talks to the server |
| `127.0.0.1` | Your own computer (also called `localhost`) |
| `5000` | The port number Flask uses |
| `/about` | The path. Flask uses this to decide which function to run. |

The home page has the path `/`.

## Routes

A **route** connects a URL path to a Python function.

```python
@app.route("/about")
def about():
    return "This is the About page"
```

- `@app.route("/about")` means: when someone opens `/about`, run the function below.
- The function's `return` value is what the browser shows.

You can have as many routes as you need:

```python
@app.route("/")
def home():
    return "Home page"


@app.route("/contact")
def contact():
    return "Contact us at help@institute.com"
```

If you open a path that has no route, Flask shows **404 Not Found**.

## A minimal Flask app

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello! Flask is working."


if __name__ == "__main__":
    app.run(debug=True)
```

| Line | Meaning |
|------|---------|
| `app = Flask(__name__)` | Create the web app |
| `app.run(debug=True)` | Start the server |
| `debug=True` | Shows clear error messages and restarts the app when you save the file. Use it only while learning and building. |

## Routes with a value in the URL

Sometimes part of the URL changes. For example, every ticket has its own page:

```
/tickets/1
/tickets/2
/tickets/3
```

We do not write one route for each ticket. We write one route with a **variable** in it:

```python
@app.route("/hello/<name>")
def hello(name):
    return f"Hello, {name}!"
```

- Opening `/hello/Rahul` shows `Hello, Rahul!`
- Opening `/hello/Sneha` shows `Hello, Sneha!`

To accept only numbers, add `int:`:

```python
@app.route("/tickets/<int:ticket_id>")
def ticket_details(ticket_id):
    return f"This is ticket number {ticket_id}"
```

Now `ticket_id` is an integer, and `/tickets/abc` shows 404.

## Returning HTML pages with render_template

Returning plain text is fine for testing, but real pages need HTML. We keep HTML in separate files inside a folder called `templates`.

```
my_app/
  app.py
  templates/
    home.html
    about.html
```

Then we use `render_template`:

```python
from flask import Flask, render_template

@app.route("/about")
def about():
    return render_template("about.html")
```

Flask looks for `about.html` inside the `templates` folder and sends it to the browser.

The folder name must be exactly `templates`. We will learn HTML properly tomorrow.

## Sending the user to another page with redirect

Sometimes a route should not show a page, but send the user somewhere else. For example, after logging in, we send the user to their tickets.

```python
from flask import redirect, url_for

@app.route("/help")
def help_page():
    return redirect(url_for("about"))
```

- `url_for("about")` gives the URL of the function named `about`, which is `/about`.
- `redirect(...)` tells the browser to go to that URL.

Why use `url_for("about")` and not just write `"/about"`? If you change the path later, `url_for` still finds the right URL. You only need to change it in one place.

Note: `url_for` takes the **function name**, not the path.

## Routes in our project

Open `app.py` in the `student-help-desk` project and find the `home` route:

```python
@app.route("/")
def home():
    if get_role():
        return redirect(url_for("tickets"))
    return redirect(url_for("login"))
```

`get_role()` is a small helper in our project. It gives the role of the logged-in user, or nothing if nobody is logged in.

This route never shows a page. It only decides where to send the user:

- Logged in: go to the tickets page
- Not logged in: go to the login page

Now find the `login` route:

```python
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # check the email and password ...
        return redirect(url_for("tickets"))

    return render_template("login.html")
```

- When you **open** the login page, Flask shows `login.html`.
- When you **submit** the form, the `if` part checks your email and password, then sends you to the tickets page.

We will learn about forms and `POST` on Day 4, and about checking passwords on Day 8. For now, see how a route can either show a page with `render_template` or send the user away with `redirect`.

## Summary

- A **request** is what the browser asks for. A **response** is what Flask sends back.
- A **route** connects a URL path to a Python function: `@app.route("/about")`.
- A route can have a value in the URL: `/tickets/<int:ticket_id>`.
- `render_template("page.html")` sends an HTML page from the `templates` folder.
- `redirect(url_for("function_name"))` sends the user to another page.
