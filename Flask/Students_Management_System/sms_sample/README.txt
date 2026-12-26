STUDENT MANAGEMENT SYSTEM — NO LOGIN VERSION

The landing page, login page and logout flow have been removed.
Opening http://127.0.0.1:5001 opens the student dashboard directly.

Files:
- app.py: Flask frontend and API proxy (no login/session)
- sample.py: FastAPI CRUD API
- templates/index.html: single-page student dashboard
- static/style.css: page styling
- requirements.txt: dependencies

RUN IN WINDOWS CMD

1. Open CMD in this project folder:
   cd /d C:\path\to\sms_no_login

2. Install packages:
   python -m pip install -r requirements.txt

3. CMD WINDOW 1 — start backend:
   python -m uvicorn sample:app --reload
   Keep this window open.
   API docs: http://127.0.0.1:8000/docs

4. CMD WINDOW 2 — start frontend:
   cd /d C:\path\to\sms_no_login
   python app.py

5. Open browser:
   http://127.0.0.1:5001

Features: add student modal, edit modal, delete confirmation,
search by full student name, unique email validation, student table.

IMPORTANT:
The supplied sample.py stores records in a Python list (in memory), not MySQL.
Records reset when the FastAPI backend restarts.
