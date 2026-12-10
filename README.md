# StudentHub - Student Management System

A small Django project for managing student details and daily attendance.

## Features
- Login and logout using Django authentication
- Dashboard with student and attendance counts
- Add, view, edit and delete student records
- Mark attendance by date
- View attendance history
- Django admin panel
- SQLite database (SQL-based; no separate database server required)

## Setup (Windows)
1. Install Python 3.10 or newer.
2. Extract the ZIP file.
3. Open the `StudentHub` folder in VS Code.
4. Open Terminal > New Terminal.
5. Run these commands:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

6. Open http://127.0.0.1:8000/
7. Log in using the superuser username and password you created.

## Admin panel
Open http://127.0.0.1:8000/admin/ and log in with the same superuser account.

## Notes
- The project uses SQLite by default. SQLite is a relational SQL database and is suitable for a small college project.
- The database file `db.sqlite3` is created automatically after running migrations.
- Create your own superuser account; no default credentials are included.
