# 26point2 – Personal Training Tracker 🏃‍♂️

## Overview

**26point2** is a full-featured workout tracking application built with Django.  
It empowers runners, cyclists, swimmers, and fitness enthusiasts to **log workouts, analyze performance, visualize training trends, and stay motivated**.

This project was designed with a focus on clean architecture, user experience, and data-driven insights, making it a practical tool for athletes while showcasing advanced Django development skills.

---

## Key Features

- **User Authentication**

  - Secure signup, login, logout, and password reset flow.
  - Profile management with profile pictures and personal bios.
  - Password change and account updates.

- **Workout Management**

  - Add workouts with type, distance, duration, date, and notes.
  - Edit and delete workouts directly from the dashboard.
  - Export all workouts to CSV for external analysis.

- **Advanced Statistics**

  - Total distance, average pace, average workout duration, and personal records.
  - Weekly mileage tracking with charts for progress monitoring.
  - Fastest pace and longest run automatically calculated.

- **Data Visualization**

  - Interactive charts powered by **Chart.js**:
    - Workout breakdown by type (pie chart).
    - Distance over time (line chart).
    - Weekly mileage trends (bar chart).

- **Clean UI**
  - Built with **Bootstrap 5** for responsiveness and modern styling.
  - Easy-to-navigate interface with a mobile-friendly navbar.

---

## Tech Stack

- **Backend:** Django 5.2.5
- **Database:** SQLite (default), easily swappable with PostgreSQL
- **Frontend:** Bootstrap 5, Chart.js
- **Forms & Styling:** Django Crispy Forms with Bootstrap5 template pack
- **Authentication:** Django’s built-in user system with extensions for profiles

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/26point2.git
cd 26point2
```

### 2. Create & Activate a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create a Superuser (admin account)

```bash
python manage.py createsuperuser
```

### 6. Run the Server

```bash
python manage.py runserver
```

Visit the app at: **http://127.0.0.1:8000/**

---

## Usage

1. **Sign Up** for a new account or log in with existing credentials.
2. **Add Workouts** (run, bike, swim, strength, or custom).
3. **Track Progress** through interactive statistics and charts.
4. **Update Profile** with personal information and a profile picture.
5. **Export Workouts** to CSV for archiving or sharing.

---

## Project Structure

```
26point2/
│
├── marathon/              # Main Django project
│   ├── settings.py        # Global settings
│   ├── urls.py            # Root URL routing
│   └── templates/         # Global templates (registration, base, etc.)
│
├── training/              # Core app
│   ├── models.py          # Workout & Profile models
│   ├── views.py           # Core logic (CRUD, stats, profile, signup)
│   ├── forms.py           # Custom forms (Workout, Profile, UserUpdate)
│   ├── urls.py            # Training-related routes
│   └── templates/training # App-specific templates
│
├── media/                 # User-uploaded profile pictures
├── requirements.txt       # Project dependencies
└── manage.py              # Django entry point
```

---

## Why This Project Stands Out

- Implements both **core Django fundamentals** and **advanced concepts** (signals, custom forms, data visualization).
- Designed for **real-world usability** with clean UI/UX.
- Balances simplicity and functionality, making it approachable yet impressive in scope.

---

## License

This project is open-source and available under the **MIT License**.

---

Made with dedication and long miles on the road 🏃‍♂️💨
