26point2
Marathon Training and Tracking Web Application

Overview
26point2 is a web application I built to help runners train for marathons and keep track of their progress. Users can create accounts, log runs, follow training plans, and see their results in charts. The idea is to combine training structure with data so runners can stay motivated and reach the 26.2 mile goal.

The project uses Django for the backend and JavaScript on the frontend. The design is mobile responsive so it works on both computers and phones.

Distinctiveness and Complexity
This project is different from the other CS50W projects. It is not a wiki, not an e-commerce store, not an email client, and not a social network. It is built specifically for runners to manage training and performance. That makes it clearly distinct.

It is also more complex than the earlier projects:

- Django models store users, runs, and training plans
- JavaScript powers interactive charts (like weekly mileage and pace tracking)
- The app uses forms, validation, authentication, and conditional rendering
- It is designed to be mobile responsive so it can be used on the go
- The scope is larger because it combines CRUD, analytics, and data visualization in one place

File Structure
app/
models.py: models for User, Run, TrainingPlan, etc.
views.py: logic for dashboards, logging runs, training plans
urls.py: URL routes
forms.py: Django forms for runs and plans
templates/: HTML templates (index, dashboard, training plan, login, register)
static/: CSS, JavaScript, and images (includes chart.js for graphs)

manage.py: Django manage script
requirements.txt: lists Python packages (Django, psycopg2, etc.)
README.md: this file

How to Run

1. Clone the repository:
   git clone https://github.com/yourusername/26point2.git
   cd 26point2

2. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate

3. Install requirements:
   pip install -r requirements.txt

4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

5. Start the server:
   python manage.py runserver

6. Open http://127.0.0.1:8000/ in your browser

Additional Information

- Mobile responsive with Bootstrap and CSS media queries
- Users must create an account to see their personal dashboard and training plan
- Charts and graphs are built with JavaScript for mileage, pace, and progress
- Future updates could connect to outside APIs like Strava or Garmin
