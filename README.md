
# Employee Management REST API

This project is a RESTful API built using **FastAPI** to manage employees in a company.
It supports CRUD operations, JWT-based authentication, filtering, pagination, and unit tests.

## Features
- JWT Authentication
- Create, Read, Update, Delete Employees
- Filtering by department and role
- Pagination (10 employees per page)
- Input validation and proper HTTP status codes

## Run Locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Authentication
```http
POST /api/token
```
Use the token in Authorization header:
```
Authorization: Bearer <token>
```
