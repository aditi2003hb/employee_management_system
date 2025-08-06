Employee Management System
An Employee Management System built using FastAPI, SQLAlchemy, Pydantic, and SQLite. This system allows HR and Admin users to manage employees, track attendance, generate performance reviews, handle payrolls, and generate reports. It features a dark theme UI and supports API routes for managing employees, departments, and more.

Technologies Used:
Python 3.11

FastAPI: Backend API framework

SQLAlchemy: ORM for interacting with the database

Pydantic: Data validation

SQLite: Database

JWT: For authentication and secure login

Hypercorn: ASGI server to run FastAPI

Bootstrap: Frontend framework for responsive UI

Jinja2: Templating engine for rendering HTML pages

Features
User Perspective:
Admin and HR User Roles:

Admins have full access to manage employee details, departments, performance, and payrolls.

HR can manage employee attendance, performance reviews, and request leave approvals.

Employees can view their own data and track their performance and attendance.

Employee Management:

Add, update, and delete employees.

Track employees' status (active/inactive) and departmental assignments.

View employee details like salary, role, department, etc.

Attendance Management:

Admin/HR can mark daily attendance for employees.

Employees can request leaves, which HR can approve or reject.

Generate attendance reports for departments or individual employees.

Performance Reviews:

Admin/HR can add quarterly or annual performance reviews for employees.

Reviews include performance ratings (e.g., 1 to 5) and feedback from managers.

Payroll and Salary Management:

Admin can update salary and pay grades for employees.

Generate payslips and track salary disbursements.

Reports and Dashboards:

Admin can generate various reports, including employee performance, attendance, and payroll.

Interactive dashboard with a summary of employee stats.

Technical Perspective:
Backend Structure:

FastAPI is used for building the RESTful APIs, offering asynchronous operations and performance.

SQLAlchemy ORM manages the SQLite database interactions.

Pydantic is used to validate the input and output data.

JWT Authentication ensures secure login for Admin and HR users.

Hypercorn serves the app asynchronously for efficient performance.

Database Schema:

Tables for employees, departments, attendance, performance reviews, and payroll are created using SQLAlchemy.

Relationships are maintained between employees and departments, employees and reviews, and employees and payrolls.

Frontend:

A dark-themed UI using Bootstrap ensures a sleek and modern interface.

Dynamic forms with JavaScript for real-time validation.

Jinja2 templates are used for rendering HTML dynamically with data from the backend.

Deployment:

The application is containerized using Docker for easy deployment.

Configured to run with Hypercorn, which efficiently serves FastAPI applications.

Getting Started
1. Clone the Repository
bash
Copy code
git clone https://github.com/aditi2003hb/employee-management-system.git
cd employee-management-system
2. Set Up Virtual Environment
bash
Copy code
python -m venv venv
source venv/bin/activate  # macOS/Linux
.\venv\Scripts\activate   # Windows
3. Install Dependencies
Ensure you have a requirements.txt with the following content:

plaintext
Copy code
fastapi
pydantic
sqlalchemy
sqlite
alembic
hypercorn
passlib
python-jose
jinja2
uvicorn
bootstrap
Then install the dependencies:

bash
Copy code
pip install -r requirements.txt
4. Set Up the Database
Run Alembic to generate and apply the database migrations:


alembic init migrations  # Initializes Alembic if you haven't done this yet
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head     # Applies the migrations to the database
5. Run the Application with Hypercorn

hypercorn app.main:app --config hypercorn_config.toml
6. Access the Application
Open your browser and go to:

http://127.0.0.1:8000/
Endpoints
1. Employee Routes:
GET /employees/: Get the list of employees.

POST /employees/: Add a new employee.

2. Attendance Routes:
GET /attendance/: Get the attendance report.

POST /attendance/: Mark attendance for employees.

3. Performance Review Routes:
GET /reviews/: Get the list of performance reviews.

POST /reviews/: Add a new performance review for an employee.

Folder Structure
plaintext
Copy code
employee_management_system/
├── app/
│   ├── __init__.py                # Initializes FastAPI app and includes routes
│   ├── main.py                    # FastAPI app
│   ├── config.py                  # App settings (e.g., database URI)
│   ├── database.py                # Database setup (SQLAlchemy & SQLite)
│   ├── models.py                  # SQLAlchemy models (Employee, Department, etc.)
│   ├── schemas.py                 # Pydantic models for validation
│   ├── crud.py                    # Functions for CRUD operations
│   ├── auth.py                    # JWT authentication
│   ├── routers.py                 # API routes (added this file)
│   ├── alembic.ini                # Alembic migration file
│   ├── templates/                 # HTML files (Jinja2 templates)
│   ├── static/                    # Static files (CSS, JS, images)
│   └── migrations/                # Database migrations (Alembic)
├── Dockerfile                     # Docker setup (optional)
├── requirements.txt              # Dependencies
└── hypercorn_config.toml         # Hypercorn configuration
Contributing
Feel free to fork the repository, create a branch for your changes, and submit pull requests. Please ensure that you write tests for any new functionality you add.

License
This project is licensed under the MIT License - see the LICENSE file for details.

Contact
Username: aditi2003hb
