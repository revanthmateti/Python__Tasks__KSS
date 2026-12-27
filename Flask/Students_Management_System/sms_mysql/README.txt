STUDENTHUB — MYSQL EDITION
===========================

This is the MySQL version of your latest StudentHub project. It keeps the
same login page, dashboard design, page URL, student forms, search, department
summary, edit and delete features. Student records are stored in MySQL instead
of SQLite.

PROJECT FILES
-------------
app.py             Flask website and student CRUD API (single server)
sms_mysql.py       MySQL connection and students table model
templates/         Existing login and dashboard pages
static/style.css   Existing project styling
student_db.sql     SQL script to create the database in Workbench
requirements.txt   Required Python packages

STEP 1 — CREATE THE DATABASE IN MYSQL WORKBENCH
------------------------------------------------
1. Open MySQL Workbench and connect to your local MySQL Server.
2. Open student_db.sql from this project, or paste and execute:

   CREATE DATABASE IF NOT EXISTS student_db
     CHARACTER SET utf8mb4
     COLLATE utf8mb4_unicode_ci;

3. Click the lightning icon to execute.
4. Refresh the Schemas panel. You should see student_db.

The application automatically creates the students table when it starts.

STEP 2 — SET YOUR MYSQL PASSWORD
--------------------------------
Open sms_mysql.py and find DEFAULT_DATABASE_URL:

   mysql+pymysql://root:YOUR_PASSWORD@127.0.0.1:3306/student_db

Replace YOUR_PASSWORD with your own MySQL password.
Do not keep the text YOUR_PASSWORD. Do not share your password.

If your MySQL username is not root, replace root too.
If your password contains characters such as @, /, # or :, URL-encode those
characters. For example, @ becomes %40.

You can alternatively set the DATABASE_URL environment variable before
starting the application.

STEP 3 — INSTALL REQUIREMENTS
-----------------------------
Open PowerShell or Command Prompt inside the extracted project folder:

   python -m venv venv
   venv\Scripts\activate
   python -m pip install -r requirements.txt

You only need to install these packages once.

STEP 4 — RUN THE WEBSITE
------------------------
Make sure your MySQL Server service is running. Then, in the same terminal:

   python app.py

Open this URL in your browser:

   http://127.0.0.1:5001

Only ONE Python server is required. The website and its API run together.
Keep the terminal window open while using the website.

LOGIN
-----
The sample login page accepts any non-empty User ID and Password, matching
the behaviour of your original sample project. This is a demonstration login,
not production-grade user authentication.

STEP 5 — CHECK STUDENT DATA IN MYSQL WORKBENCH
----------------------------------------------
In MySQL Workbench, execute:

   USE student_db;
   SELECT * FROM students ORDER BY id DESC;

When you add, edit or delete a student on the website, the changes are saved
directly to MySQL. Records remain after closing and reopening the application.

IMPORTANT
---------
- This version uses MySQL, not SQLite.
- The website URL remains http://127.0.0.1:5001.
- MySQL Workbench is used to create and inspect the database. MySQL Server
  must be installed and running; Workbench alone is not the database server.
- Existing SQLite students.db data is not automatically copied into MySQL.
  This is a new MySQL database unless you import records separately.

TROUBLESHOOTING
---------------
Access denied:
  Check the username and password in sms_mysql.py.

Unknown database 'student_db':
  Run the CREATE DATABASE command in Step 1.

Can't connect to MySQL server:
  Start the MySQL Server service (Workbench is only the client tool).

Website does not start:
  Confirm requirements were installed and port 5001 is not already in use.

Python command not found:
  Install Python 3.10+ and select the option to add Python to PATH.
