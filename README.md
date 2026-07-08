# Blog API

A RESTful Blog API built using FastAPI and PostgreSQL.

This project demonstrates authentication, CRUD operations, database integration, and REST API development using modern Python backend technologies.

## Features

- User Registration
- User Login (JWT Authentication)
- Create Blog
- Read Blogs
- Update Blog
- Delete Blog
- Input Validation
- Database Integration

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- JWT Authentication
- Git & GitHub

## Installation

```bash
git clone https://github.com/vinay-manikanta001/blog-api.git
```

```bash
cd blog-api
```

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
uvicorn main:app --reload
```

## API Documentation

After running the project, open:

```text
http://127.0.0.1:8000/docs
```

Interactive API documentation is available using Swagger UI.

## Project Structure

```text
blog-api/
│── main.py
│── requirements.txt
│── README.md
│── app/
│── routers/
│── models/
│── schemas/
│── database.py
```

## Future Improvements

- Email Verification
- Password Reset
- Docker Support
- AWS Deployment
- CI/CD Pipeline

## Author

**Vinay Manikanta**