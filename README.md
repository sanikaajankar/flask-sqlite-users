# Flask SQLite Users Directory

A Python Flask web application that connects to a SQLite database, queries all records from the `users` table, and renders them cleanly on an HTML web page using Jinja2.

## Features
- **Explicit `'users'` Table Schema**: Uses Flask-SQLAlchemy with `__tablename__ = 'users'` and automatic table initialization.
- **Web Page Listing (`GET /` & `GET /users`)**: Queries all users and renders them in a structured HTML table with empty-state and database error handling.
- **Clean Architecture**: Separates database querying (`app.py`) from presentation (`templates/users.html`).

## How to Run Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Start the Flask server: `python app.py`
3. Open `http://localhost:5000/users` in your web browser.
