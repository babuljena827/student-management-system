# 🎓 Student Management System

A full-featured, role-based Student Management System built with Django — designed for colleges to manage students, teachers, attendance, grades, and fees through a clean, custom-designed web portal.

**Live Demo:** _[add your deployed link here once live]_

---

## ✨ Features

- **Role-based access** — separate dashboards and permissions for Admin, Teacher, and Student
- **Student & Teacher management** — admins can create accounts with linked profiles in one step
- **Attendance tracking** — teachers mark attendance (restricted to their own subjects); students view their attendance history with an auto-calculated percentage
- **Grades** — teachers enter exam marks; students view results with percentage breakdowns and a grade-trend chart
- **Fees** — admins set fee records; students view their balance and payment status
- **PDF report cards** — students can download a formatted PDF of their grades
- **Search** — admins can search students and teachers by name, roll number, or employee ID
- **Dashboard analytics** — attendance and grade-trend charts (Chart.js) on the student dashboard
- **Custom theming** — configurable college name (single setting updates login page, navbar, admin panel, and PDF exports)
- **Installable PWA** — can be installed as an app on desktop or mobile
- **Custom-designed UI** — navy & gold theme across login, dashboards, forms, tables, and the Django admin panel

---

## 🛠️ Tech Stack

- **Backend:** Django 6.0 (Python)
- **Database:** SQLite (development) — PostgreSQL-ready for production
- **Frontend:** Django templates, Bootstrap 5, custom CSS
- **Charts:** Chart.js
- **PDF Generation:** ReportLab
- **Static files (production):** WhiteNoise
- **Deployment-ready for:** Render / any WSGI-compatible host

---

## 📂 Project Structure

```
smsproject/          # Project settings, URLs
accounts/            # Custom User model, authentication, login
students/            # Student profiles, dashboard, search
teachers/             # Teacher profiles, dashboard, search
courses/             # Course & Subject models
attendance/          # Attendance marking & viewing
grades/              # Grade entry, viewing, PDF report cards
fees/                # Fee records & status
templates/           # Shared base template, admin overrides
static/              # CSS, icons, manifest.json, service worker
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Clone the repo
git clone https://github.com/babuljena827/student-management-system.git
cd student-management-system

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create an admin account
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` — you'll be redirected to the login page.

### First-time setup
1. Log in with your superuser account
2. In the admin panel, set your user's **Role** to `admin`
3. Add a **Course** and **Subject** via the admin panel
4. Use the **Add Student** / **Add Teacher** quick-action buttons on the admin dashboard to create accounts

---

## 👥 User Roles

| Role | Access |
|------|--------|
| **Admin** | Full admin panel, add/search students & teachers, manage courses, set fees |
| **Teacher** | Mark attendance and add grades — restricted to their own assigned subjects |
| **Student** | View their own attendance, grades, fee status, and download report cards |

---

## 📸 Screenshots

_Add screenshots of the login page, dashboards, and admin panel here._

---

## 📄 License

This project is open for educational and personal use.

---

## 🙋 Author

Built by [Babul Jena](https://github.com/babuljena827)

