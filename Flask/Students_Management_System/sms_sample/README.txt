STUDENT DIRECTORY
=================

A responsive student directory built with Python Flask, SQLite, HTML, CSS and JavaScript.

FEATURES
--------
* Sign-in page before opening the student dashboard.
* Login accepts any non-empty User ID and Password (demo login; no account database).
* Logout returns to the sign-in page.
* Dashboard and student APIs are protected by the login session.
* Add, view, search, edit and delete student profiles.
* Dashboard cards show total students and unique departments.
* Click the Departments card to view each department and its student count.
* Data is stored in students.db and remains available after restarting.

RUN ON WINDOWS
--------------
1. Extract this ZIP file.
2. Open the extracted Student_Management_Pro folder.
3. Open Command Prompt or PowerShell in this folder.
4. Create and activate the virtual environment:

   python -m venv venv
   venv\\Scripts\\activate

5. Install the requirement:

   python -m pip install -r requirements.txt

6. Start the application:

   python app.py

7. Open http://127.0.0.1:5001 in your browser.
8. Enter any User ID and any Password, then select Continue.

IMPORTANT LOGIN NOTE
--------------------
This login is a demonstration gate as requested: it checks that both fields
are filled in, but it does not verify a registered account or provide
production-grade authentication. Do not use it to protect real or sensitive
student information without adding real user accounts, password hashing,
CSRF protection and a production secret key.

DATA
----
Student information is saved in students.db in this folder. The database is
created automatically. To reset all records, stop the app and delete
students.db; it will be recreated automatically.

Requires Python 3.10 or newer. Internet is only needed for first-time Flask
installation and optional Google Fonts.
