# Day 2: Hands-on

Today you will run a small Flask app with a few routes, then add your own pages.

## Part 1: Run the app

Activate your virtual environment (from Day 1), then go to the `day2/hands_on` folder:

```
cd day2/hands_on
```

Run the app:

```
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Part 2: Try every route

Open each URL and write down what you see:

| URL | What happens? |
|-----|---------------|
| `http://127.0.0.1:5000/` | |
| `http://127.0.0.1:5000/about` | |
| `http://127.0.0.1:5000/hello/Rahul` | |
| `http://127.0.0.1:5000/hello/your-name` | |
| `http://127.0.0.1:5000/tickets/5` | |
| `http://127.0.0.1:5000/tickets/abc` | |
| `http://127.0.0.1:5000/help` | |
| `http://127.0.0.1:5000/xyz` | |

Answer these questions:

1. Why does `/tickets/abc` show 404, but `/tickets/5` works?
2. When you open `/help`, what is the URL in the address bar afterwards? Why?
3. Why does `/xyz` show 404?

## Part 3: Read the code

Open `app.py` and find:

1. The function that runs when you open `/about`
2. The route that uses `redirect`
3. The route that has `<name>` in it

Then open the `templates` folder and look at `home.html` and `about.html`.

## Part 4: Add a Contact page

1. Create a new file `templates/contact.html`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Contact | Student Help Desk</title>
</head>
<body>
    <h1>Contact</h1>
    <p>Email: help@institute.com</p>
    <p>Phone: 98765 43210</p>

    <p><a href="/">Back to home</a></p>
</body>
</html>
```

2. Add a new route in `app.py` (above the line `if __name__ == "__main__":`):

```python
@app.route("/contact")
def contact():
    return render_template("contact.html")
```

3. Save the file and open `http://127.0.0.1:5000/contact`.

4. Add a link to the Contact page in `home.html`:

```html
<p><a href="/contact">Contact page</a></p>
```

## Part 5: Practice on your own

1. Add a route `/student/<name>` that shows: `Student name: Rahul`
2. Add a route `/support` that redirects to the Contact page using `redirect(url_for("contact"))`.
3. Change the text on the About page and check it in the browser.

## Part 6: Look at the project's routes

Open `app.py` in the `student-help-desk` project and find the `home` and `login` routes.

1. What does the `home` route do when you are not logged in?
2. Which line in the `login` route shows the login page?
3. Find two more routes in the project. Write down their path and function name.

## Common problems

| Problem | Fix |
|---------|-----|
| `TemplateNotFound` | The HTML file must be inside the `templates` folder, and the name must match exactly |
| `404 Not Found` | Check the path in `@app.route(...)` and the URL you typed |
| `BuildError` from `url_for` | Use the function name, not the path: `url_for("contact")`, not `url_for("/contact")` |
| Changes do not show | Save the file, then refresh the browser |
