26point2
Marathon Training and Tracking Web Application

Overview
26point2 is a web application I built to help runners train for marathons and keep track of their progress. Users can create accounts, log runs, follow training plans, and see their results in charts. The idea is to combine training structure with data so runners can stay motivated and reach the 26.2 mile goal.

The project uses Django for the backend and JavaScript on the frontend. The design is mobile responsive so it works on both computers and phones.

Distinctiveness and Complexity

The idea for 26point2 came from wanting to build something practical that I would actually use. I run and train regularly, and I know how important it is to track mileage, pace, and training plans. None of the course projects deal with structured training, performance tracking, or data visualization. Building a marathon training app gave me the chance to take skills from the course and apply them to a completely different domain that has real world value.

This project is very different from the four course projects. The Wiki project is a basic content management system, while 26point2 is focused on structured training data, which is more complex because of scheduling, user progress, and analytics. The Commerce project is about buying and selling items, but 26point2 is not about transactions at all. The Mail project is an email client, while 26point2 focuses on workouts and training logs rather than messaging. The Network project is about social interactions and following users, but 26point2 is centered on individual performance and training, not building a social feed. By comparing these side by side, it is clear that 26point2 is distinct in purpose and design.

In terms of complexity, the project required more than simple CRUD operations. It uses multiple Django models to handle users, runs, and training plans. These models interact in ways that require logic beyond just storing and retrieving records. For example, a training plan has to generate a schedule that adapts to dates and distances, while a run log has to store metrics like mileage and pace that can then be aggregated for charts. Authentication was implemented to give users personalized dashboards, which adds another layer of complexity beyond anonymous CRUD.

On the frontend, I wanted the app to be interactive and useful, so I added JavaScript features like dynamic charts to show weekly mileage or pace trends. This required pulling data from the backend and displaying it in a way that updates without full page reloads. I also made the entire application responsive so it works on phones, which is important because runners often log workouts from mobile devices. Making the site usable across different screen sizes added more design and testing challenges.

Finally, the project was designed with future expansion in mind. While the course requirements only asked for Django, JavaScript, and responsiveness, I structured the app so it could eventually connect with external APIs like Strava or Garmin to import workout data automatically. This shows that the project is not just a class assignment but a foundation for something that could be taken further. These decisions make 26point2 more complex and ambitious than the other projects, while staying practical and well defined.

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
