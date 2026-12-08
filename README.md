# Employee Task and Project Management System

## Project Overview
A backend application developed using Python and FastAPI to manage employee tasks and projects through REST APIs.

## Technologies Used
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- REST API
- Swagger UI
- Pytest

## Features
- Create, view, update and delete tasks.
- Create, view, update and delete projects.
- Partial updates using PATCH.
- Input validation using Pydantic.
- SQLite database integration.
- Automatic API documentation using Swagger UI.
- Automated API tests.

## Project Structure
```text
EMS_project/
├── app/
│   ├── routers/
│   │   ├── tasks.py
│   │   └── projects.py
│   ├── schemas/
│   │   ├── tasks.py
│   │   └── projects.py
│   ├── services/
│   │   ├── tasks.py
│   │   └── projects.py
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   └── models.py
├── tests/
│   └── test_api.py
├── requirements.txt
├── .gitignore
└── README.md
