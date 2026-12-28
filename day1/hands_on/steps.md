# Day 1: Hands-on

Today you will set up Flask, run your first Flask app, and then run the full Student Help Desk project.

## Part 1: Check Python

Open a terminal (Command Prompt on Windows) and type:

```
python --version
```

You should see something like `Python 3.12.1`.

If it does not work on Mac or Linux, try `python3 --version` and use `python3` instead of `python` in all the steps below.

## Part 2: Create a virtual environment

Go to the `hands_on` folder:

```
cd day1/hands_on
```

Create a virtual environment called `venv`:

```
python -m venv venv
```

Activate it.

Windows:
```
venv\Scripts\activate
```

Mac / Linux:
```
source venv/bin/activate
```

You will now see `(venv)` at the start of the line in your terminal.

## Part 3: Install Flask

```
pip install flask
```

## Part 4: Run your first Flask app

Open `hello.py` and read the code:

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
| `from flask import Flask` | Bring Flask into our file |
| `app = Flask(__name__)` | Create our web app |
| `@app.route("/")` | When someone opens the home page `/`, run the function below |
| `def home():` | The function that makes the page |
| `return "Hello! ..."` | The text sent back to the browser |
| `app.run(debug=True)` | Start the server. `debug=True` shows errors clearly and reloads when you save the file. |

Run it:

```
python hello.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

You should see: **Hello! Flask is working.**

Now change the text inside `return`, save the file, and refresh the browser. Your new text appears.

To stop the server, press `Ctrl + C` in the terminal.

## Part 5: Run the Student Help Desk project

Keep `venv` active and go to the `student-help-desk` project folder. For example, if it is on your Desktop:

```
cd Desktop/student-help-desk
```

Create the database with sample data:

```
python init_db.py
```

You should see: `Database created: helpdesk.db`

Start the app:

```
python app.py
```

Open `http://127.0.0.1:5000` in your browser. You will see the login page.

## Part 6: Explore the app

Use these sample accounts:

| Role    | Email              | Password   |
|---------|--------------------|------------|
| Admin   | admin@helpdesk.com | admin123   |
| Staff   | priya@helpdesk.com | staff123   |
| Student | rahul@student.com  | student123 |

Follow one ticket from start to end:

1. Log in as **Rahul**. Click **New Ticket** and create a ticket. Log out.
2. Log in as **Admin**. Open Rahul's new ticket. Give it to **Priya Sharma**, set the priority, and click **Save**. Log out.
3. Log in as **Priya**. Open the ticket and click **Start Working**. Write a reply, then click **Mark as Resolved**. Log out.
4. Log in as **Rahul**. Open the ticket and click **Yes, Close Ticket**.

## Part 7: Answer these questions

1. What does Rahul see in the top menu? What does the admin see? Why are they different?
2. Log in as Priya. Can she see all tickets, or only some? Why?
3. After a ticket is closed, can anyone add a reply?
4. What does the dashboard show?

## Common problems

| Problem | Fix |
|---------|-----|
| `python` is not recognized | Try `python3`, or install Python and tick "Add Python to PATH" |
| `No module named flask` | Activate `venv` again, then run `pip install flask` |
| `no such table` | Run `python init_db.py` first |
| The page does not open | Check that `python app.py` is still running in the terminal |
