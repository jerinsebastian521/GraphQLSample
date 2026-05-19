# GraphQL Sample Project

A sample backend application built using Django and GraphQL to demonstrate modern API development with queries, mutations, authentication, and PostgreSQL integration.

This project is designed as a beginner-friendly learning project for understanding GraphQL implementation in Django applications.

---

# Repository

https://github.com/jerinsebastian521/GraphQLSample

---

# Features

- Django backend setup
- GraphQL API integration
- GraphQL Queries
- GraphQL Mutations
- CRUD Operations
- PostgreSQL database integration
- JWT Authentication
- Environment variable configuration
- Modular project structure
- API testing support
- Beginner-friendly architecture

---

# Tech Stack

- Python
- Django
- GraphQL
- Graphene-Django
- PostgreSQL
- JWT Authentication

---

# Project Structure

```bash
GraphQLSample/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── schema.py
│   └── wsgi.py
│
├── apps/
│   ├── users/
│   ├── products/
│   └── orders/
│
├── manage.py
├── requirements.txt
├── .env
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/jerinsebastian521/GraphQLSample.git

cd GraphQLSample
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root directory.

```env
DEBUG=True

SECRET_KEY=your_secret_key

DB_NAME=graphql_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

---

# Database Setup

Run migrations:

```bash
python manage.py makemigrations

python manage.py migrate
```

---

# Create Superuser

```bash
python manage.py createsuperuser
```

---

# Run Development Server

```bash
python manage.py runserver
```

Server will run on:

```bash
http://127.0.0.1:8000/
```

---

# GraphQL Endpoint

```bash
http://127.0.0.1:8000/graphql/
```

---

# Sample GraphQL Query

```graphql
query {
  allProducts {
    id
    name
    price
  }
}
```

---

# Sample GraphQL Mutation

```graphql
mutation {
  createProduct(
    name: "Laptop",
    price: 50000
  ) {
    product {
      id
      name
      price
    }
  }
}
```

---

# JWT Authentication Example

## Generate Token

```graphql
mutation {
  tokenAuth(
    username: "admin",
    password: "admin123"
  ) {
    token
  }
}
```

---

# Installed Packages

```txt
Django
graphene-django
django-graphql-jwt
psycopg2
python-dotenv
```

---

# API Testing Tools

You can test the API using:

- GraphQL Playground
- Altair GraphQL Client
- Postman
- Insomnia

---

# Learning Objectives

This project helps in understanding:

- Django project structure
- GraphQL basics
- Queries and Mutations
- API Authentication
- PostgreSQL integration
- Backend API development
- JWT Authentication flow
- Modular architecture

---

# Future Improvements

- Role-based permissions
- Refresh token support
- Pagination
- Filtering & Search
- Docker support
- Redis caching
- GraphQL subscriptions
- Unit testing
- CI/CD setup
- Swagger/OpenAPI integration

---

# Commands Reference

## Run Server

```bash
python manage.py runserver
```

## Create Migrations

```bash
python manage.py makemigrations
```

## Apply Migrations

```bash
python manage.py migrate
```

## Create Superuser

```bash
python manage.py createsuperuser
```

---

# Author

Jerin Sebastian

Associate Software Developer | Backend Developer

---

# License

This project is open-source and available for learning and educational purposes.
