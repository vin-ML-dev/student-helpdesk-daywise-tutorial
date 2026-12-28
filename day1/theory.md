# Day 1: Project Introduction and Setup

## What are we building?

We are building a **Student Help Desk**. It is a website where students ask for help when they have a problem, and the support team solves it.

For example:

- A class recording is not opening
- A student did not get their course certificate
- A lab computer is not working
- A student cannot log in to the student portal

Instead of sending messages on WhatsApp or email, where things get lost, the student creates a **ticket** on the website.

## What is a ticket?

A ticket is **one help request**. Each ticket has:

| Field       | Example |
|-------------|---------|
| Number      | TKT-5 |
| Subject     | Python class recording will not open |
| Description | The recording shows an error when I click play |
| Category    | Class Recording |
| Priority    | High |
| Status      | Open |
| Student     | Rahul Verma |
| Staff       | Priya Sharma |
| Replies     | Messages between the student and the staff |

All the details of one problem stay together in one place, so nothing gets lost.

## Where is this used in real life?

This kind of app is called a **ticketing system**. It is used in many places:

- **Training institutes and colleges:** students report problems
- **Customer support:** a customer asks an online shop about a refund
- **Company IT help desk:** an employee reports a laptop or email problem

Real tools like **Zendesk** and **Freshdesk** work the same way.

## Who uses the app?

Our app has 3 types of users. These are called **roles**.

| Role    | What they can do |
|---------|------------------|
| Student | Sign up, create tickets, see their own tickets, reply, close a ticket |
| Staff   | See tickets given to them, reply, change the status |
| Admin   | See all tickets, give tickets to staff, set priority, see the dashboard, add and remove staff |

Students create their own account on the Sign Up page. Staff accounts are added by the admin. The admin account is created when we set up the database.

A student can **never** see another student's tickets.

## Ticket status

Every ticket moves through 4 steps:

```
Open  -->  In Progress  -->  Resolved  -->  Closed
```

| Status      | Meaning | Who changes it |
|-------------|---------|----------------|
| Open        | Student created the ticket | Set automatically |
| In Progress | Staff are working on it | Staff |
| Resolved    | Staff think it is fixed | Staff |
| Closed      | Student agrees it is fixed | Student |

## Example: one ticket from start to end

1. Rahul logs in and creates a ticket: "Python class recording will not open".
2. The ticket is saved with status **Open**.
3. The admin gives the ticket to Priya (staff) and sets the priority to **High**.
4. Priya starts working. The status becomes **In Progress**.
5. Priya replies, fixes the problem and marks it **Resolved**.
6. Rahul checks the recording. It works, so he **closes** the ticket.

## Tools we will use

| Tool        | What it does in our project |
|-------------|-----------------------------|
| Python      | The main language. All the logic is written in Python. |
| Flask       | Turns our Python code into a website. |
| SQLite      | The database. Saves users, tickets and replies. It comes with Python. |
| HTML        | Builds the pages: forms, tables, buttons. |
| CSS         | Makes the pages look good: colours, spacing, fonts. |

You already know Python and SQL. Flask, HTML and CSS are new, and we will learn them step by step.

## How does a website work?

When you open a page, this happens:

```
Browser  ---- asks for a page ---->  Flask (Python)
                                         |
                                         | reads or saves data
                                         v
                                     Database (SQLite)
                                         |
Browser  <---- sends back a page ----  Flask (Python)
```

1. You type a URL or click a button in the **browser**.
2. The browser sends a **request** to our Flask app.
3. Flask runs our Python code. It may read or save data in the **database**.
4. Flask sends back an HTML page. This is called the **response**.
5. The browser shows the page.

## Project folder structure

```
student-help-desk/
  app.py              # All the pages (routes) and Python logic
  init_db.py          # Creates the database and adds sample data
  schema.sql          # SQL to create the 4 tables
  requirements.txt    # Python packages we need (Flask)
  static/
    style.css         # Design of all pages
  templates/          # HTML pages
    base.html         # Common layout (top menu) used by all pages
    login.html
    signup.html
    tickets.html      # List of tickets
    new_ticket.html   # Form to create a ticket
    ticket.html       # One ticket with its replies
    dashboard.html    # Ticket counts for the admin
    users.html        # List of all users for the admin
    add_staff.html    # Form for the admin to add a staff member
```

When the app runs, it also creates a file called `helpdesk.db`. This is our database.

## Important words

| Word | Meaning |
|------|---------|
| Web app | A program that runs in the browser |
| Server | The program that answers the browser's requests. Here, our Flask app. |
| Request | What the browser asks for |
| Response | What the server sends back |
| Database | Where data is saved permanently |
| Virtual environment | A separate space for one project's Python packages |
| pip | The tool used to install Python packages |
| Role | The type of user: student, staff or admin |

## Summary

- We are building a help desk where students raise tickets and staff solve them.
- There are 3 roles: student, staff and admin.
- A ticket goes from Open to In Progress to Resolved to Closed.
- We use Python, Flask, SQLite, HTML and CSS.
- The browser sends a request, Flask runs Python code, and sends back a page.
