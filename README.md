# Skill Based Career Management System

A web-based career management system built with Python and Django. Users can register, manage their profile, take skill exams, track skill progress and apply for jobs. Admins manage jobs, exams, users, subscriptions and reports.

## Features
- User registration, login and profile management
- Skill exams with questions and results, and skill progress tracking
- Job listings and job applications
- Career recommendation by category
- Subscription payments using Razorpay
- Notifications and user feedback
- Admin dashboard with reports

## Tech Stack
- Python, Django
- HTML, CSS, JavaScript, Bootstrap
- SQLite

## How to Run
1. Clone the repository.
2. Install Django: `pip install django razorpay`
3. Set these environment variables (or edit `career/settings.py` locally, and never upload your real keys):
   - `DJANGO_SECRET_KEY`
   - `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`
   - `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`
4. Run `python manage.py migrate`
5. Run `python manage.py runserver`
6. Open `http://127.0.0.1:8000/` in your browser.

## Author
Priyanandana P
