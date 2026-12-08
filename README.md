## Project Screenshots

<p align="center">
  <img src="screenshots/EMS_dashboard.png" width="48%" alt="EMS Dashboard">
  <img src="screenshots/EMS_working.png" width="48%" alt="EMS Working">
</p>

# Employee Task and Project Management System

A backend-driven Employee Task and Project Management System built using **Python and FastAPI**. The application provides REST APIs to manage projects and tasks, with database integration, input validation, and an interactive web interface.

## Project Screenshots

### EMS Dashboard
![EMS Dashboard](screenshots/EMS_dashboard.png)

### Application Working
![EMS Working](screenshots/EMS_working.png)

## Features

- Create, retrieve, update, and delete tasks.
- Create, retrieve, update, and delete projects.
- Partial updates using PATCH requests.
- Input validation using Pydantic.
- SQLite database integration using SQLAlchemy.
- Interactive frontend dashboard.
- Automatic API documentation with Swagger UI.
- Automated API testing using Pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLAlchemy | Database ORM |
| SQLite | Database |
| Pydantic | Data validation |
| HTML | Frontend interface |
| Pytest | Automated testing |
| HTTPX | API testing |

## Project Structure

```text
EMS_project/
│
├── app/
│   ├── routers/
│   │   ├── tasks.py
│   │   └── projects.py
│   │
│   ├── schemas/
│   │   ├── employees.py
│   │   ├── tasks.py
│   │   └── projects.py
│   │
│   ├── services/
│   │   ├── tasks.py
│   │   └── projects.py
│   │
│   ├── static/
│   │   └── index.html
│   │
│   ├── database.py
│   ├── models.py
│   └── main.py
│
├── tests/
│   └── test_api.py
│
├── screenshots/
│   ├── EMS_dashboard.png
│   └── EMS_working.png
│
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rajpurohitpushpendra/Employee-task-and-project-management-system-tool.git
```

### 2. Navigate to the project directory

```bash
cd Employee-task-and-project-management-system-tool
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

- Application: http://127.0.0.1:8000/
- Swagger API Documentation: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

## Running Tests

Run the automated test suite using:

```bash
pytest -v
```

### Test Results

**6 Tests Passed**

- Home endpoint
- Health endpoint
- Task CRUD operations
- Project CRUD operations
- Missing task handling
- Missing project handling

## Database

The application uses SQLite with SQLAlchemy for database operations. The database is managed locally by the application.

## Internship Project

**Organization:** Amnex Infotechnologies

**Role:** Software Development Intern

**Project:** Employee Task and Project Management System

**Technologies:** Python, FastAPI, SQLAlchemy, SQLite, REST APIs

Developed as part of the software development internship, focusing on backend API development, database integration, application functionality, and testing.

---

## Author

**Pushpendra Rajpurohit**

- GitHub: [@rajpurohitpushpendra](https://github.com/rajpurohitpushpendra)

---

*Built with Python and FastAPI.*
