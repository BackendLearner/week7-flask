# Week 7 – Flask REST API with Layered Architecture

## 1. Project Overview

This project implements a RESTful API for managing assets using Flask, SQLAlchemy, MySQL, and Pydantic.

The application follows a layered architecture that separates HTTP request handling, business logic, and database operations.

It uses the Flask application factory pattern, environment-based configuration, centralized error handling, structured logging, and automated testing with Pytest.

## 2. Technologies Used

- Python 3.14
- Flask 3.x
- SQLAlchemy 2.0
- MySQL
- Alembic
- Pydantic v2
- Pytest
- python-dotenv

## 3. Project Structure

```text
week7-flask/
│
├── app/
│   ├── assets/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── schemas.py
│   │   ├── service.py
│   │   └── repository.py
│   │
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── errors.py
│   └── logging_setup.py
│
├── migrations/
├── tests/
│   ├── conftest.py
│   └── test_assets.py
│
├── .env
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## 4. Architecture

The application follows a layered architecture:

- **Routes Layer:** Handles HTTP requests, request data, and HTTP responses.
- **Service Layer:** Contains business logic, validates business rules, and manages database transactions.
- **Repository Layer:** Handles database operations using SQLAlchemy.
- **Models Layer:** Defines database tables, columns, constraints, and relationships.
- **Schemas Layer:** Validates incoming request data using Pydantic v2.

The request flow is:

```text
Client Request
      |
      v
Routes Layer
      |
      v
Service Layer
      |
      v
Repository Layer
      |
      v
MySQL Database
```

## 5. Database Configuration

The application uses MySQL with separate databases for development and testing.

Create a `.env` file in the project root and configure:

```env
SECRET_KEY=your-secret-key
DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost/climbrisk_orm

TEST_SECRET_KEY=your-test-secret-key
TEST_DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost/climbrisk_test
```

Replace `YOUR_PASSWORD` with your MySQL password.

The application loads environment variables using `python-dotenv`.

**Note:** The `.env` file contains sensitive information and should not be committed to GitHub. Use `.env.example` to share the required environment variable names and example values.

## 6. Installation

### Create a virtual environment

```powershell
python -m venv venv
```

### Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

## 7. Database Migration

Apply database migrations using Alembic:

```powershell
alembic upgrade head
```

This applies all pending migrations and creates or updates the required database tables.

## 8. Running the Application

The application uses the Flask application factory pattern through `create_app()`.

Run the development application using:

```powershell
python -c "from app import create_app; create_app('development').run(debug=True)"
```

The API will be available at:

`http://127.0.0.1:5000`

The application supports environment-based configurations:

- Development
- Testing
- Production

## 9. API Endpoints

Base URL: `/api/assets`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/assets/` | Retrieve all assets |
| GET | `/api/assets/{asset_id}` | Retrieve an asset by ID |
| POST | `/api/assets/` | Create a new asset |
| PUT | `/api/assets/{asset_id}` | Update an existing asset |
| DELETE | `/api/assets/{asset_id}` | Delete an asset |

## 10. API Examples

Base URL: `http://127.0.0.1:5000/api/assets`

### 10.1 Get All Assets

**Request:**

```http
GET /api/assets/
```

**Expected Response: HTTP 200**

```json
[
  {
    "asset_id": 1,
    "portfolio_id": 1,
    "asset_name": "Office Building",
    "asset_type": "Commercial",
    "city": "Pune",
    "asset_value": "5000000.00"
  }
]
```

### 10.2 Get Asset by ID

**Request:**

```http
GET /api/assets/1
```

**Expected Response: HTTP 200**

```json
{
  "asset_id": 1,
  "portfolio_id": 1,
  "asset_name": "Office Building",
  "asset_type": "Commercial",
  "city": "Pune",
  "asset_value": "5000000.00"
}
```

### 10.3 Create an Asset

**Request:**

```http
POST /api/assets/
Content-Type: application/json
```

**Request Body:**

```json
{
  "portfolio_id": 1,
  "asset_name": "New Office Building",
  "asset_type": "Commercial",
  "city": "Mumbai",
  "asset_value": 7500000
}
```

**Expected Response: HTTP 201**

```json
{
  "message": "Asset created successfully",
  "asset_id": 13,
  "portfolio_id": 1,
  "asset_name": "New Office Building",
  "asset_type": "Commercial",
  "city": "Mumbai",
  "asset_value": "7500000"
}
```

### 10.4 Update an Asset

**Request:**

```http
PUT /api/assets/1
Content-Type: application/json
```

**Request Body:**

```json
{
  "portfolio_id": 1,
  "asset_name": "Updated Office Building",
  "asset_type": "Commercial",
  "city": "Pune",
  "asset_value": 8000000
}
```

**Expected Response: HTTP 200**

```json
{
  "message": "Asset updated successfully",
  "asset_id": 1,
  "asset_name": "Updated Office Building"
}
```

### 10.5 Delete an Asset

**Request:**

```http
DELETE /api/assets/1
```

**Expected Response: HTTP 204**

No response body is returned for a successful deletion.

### 10.6 Validation Error Example

**Request:**

```http
POST /api/assets/
Content-Type: application/json
```

**Request Body:**

```json
{
  "portfolio_id": 1,
  "asset_name": "",
  "asset_type": "Commercial",
  "city": "Mumbai",
  "asset_value": -500
}
```

**Expected Response: HTTP 422**

The API returns a JSON error response containing validation details for invalid fields such as `asset_name` and `asset_value`.

### 10.7 Not Found Error Example

**Request:**

```http
GET /api/assets/99999
```

**Expected Response: HTTP 404**

The API returns a JSON error response indicating that the asset was not found.

## 11. Validation and Error Handling

The application implements request validation and centralized error handling.

- Pydantic v2 validates incoming request data.
- Invalid input returns HTTP 422.
- Missing assets return HTTP 404.
- Invalid portfolio references return HTTP 404.
- Duplicate asset names within the same portfolio return HTTP 409.
- Unexpected errors return HTTP 500 without exposing internal details.
- Custom API error classes handle application-specific errors.
- Global error handlers provide consistent JSON error responses.
- Request IDs are included in error responses to help identify and trace requests.

## 12. Logging

The application uses Python's logging module instead of `print()`.

Logging features include:

- Unique request ID generation for every request.
- Request ID storage using Flask's `g` object.
- Request ID included in every log line.
- Request ID included in response headers (`X-Request-ID`) and error responses.
- HTTP method and request path logging.
- HTTP response status code logging.
- Request processing duration in milliseconds.
- Flask `before_request` and `after_request` hooks.
- Custom logging filter and formatter.

## 13. Running Tests

Run the test suite using:

```powershell
python -m pytest -v
```

The test suite uses Pytest fixtures and Flask's `app.test_client()` to test API endpoints without starting a web server.

The tests use a separate MySQL test database (`climbrisk_test`) and prepare the required test data before each test.

The test suite covers:

- Successful asset creation (201).
- Request validation errors (422).
- Retrieving all assets.
- Retrieving an asset by ID.
- Missing asset errors (404).
- Updating assets (200).
- Deleting assets (204).
- Invalid portfolio errors (404).
- Duplicate asset conflicts (409).
- Request ID handling.

**Current Test Result: 12 tests passed.**

## 14. Learning Outcomes

- Implemented the Flask application factory pattern.
- Understood environment-based configuration for Development, Testing, and Production.
- Implemented layered architecture using Routes, Service, and Repository layers.
- Developed REST API CRUD operations.
- Used SQLAlchemy 2.0 for database interactions.
- Used Pydantic v2 for request validation.
- Implemented database transaction management.
- Configured Alembic database migrations.
- Implemented custom API errors and centralized error handling.
- Used Flask application and request contexts.
- Implemented structured logging and request ID tracking.
- Wrote automated API tests using Pytest and Flask's test client.
