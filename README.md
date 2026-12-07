# Django Calculator Web App

A web-based arithmetic calculator built using Python and the Django framework. This project demonstrates core Django MVT (Model-View-Template) architecture, URL routing, function-based views, and HTML form handling.

## Features
- Perform basic arithmetic operations (Addition, Subtraction, Multiplication, Division)
- Separate function-based views for each operation in `views.py`
- Dynamic result rendering using Django Template Language (DTL)
- Input reset functionality to clear fields back to zero

## Tech Stack
- Backend: Python 3, Django 5
- Frontend: HTML5, CSS3

## Project Structure
calciproject/
├── calciapp/
│   ├── templates/
│   │   └── addition.html
│   ├── urls.py
│   └── views.py
├── calciproject/
│   ├── settings.py
│   └── urls.py
└── manage.py

## How to Run Locally

1. Clone the repository:
   git clone https://github.com/your-username/your-repo-name.git

2. Navigate to the project directory:
   cd calciproject

3. Run the Django development server:
   python manage.py runserver

4. Open your browser and visit:
   http://127.0.0.1:8000/