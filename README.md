# Zugix Project API

A RESTful backend API built with Flask, designed to allow
software developers to securely manage their own projects.

This project is being developed as part of the BE106
backend development capstone and as a professional
portfolio project for Zugix.

## Project Status

Currently in development.

Implemented features:

- Flask application factory
- Environment-based configuration
- SQLAlchemy database integration
- Flask-Migrate database migrations
- Health check endpoint
- User database model
- User registration
- Registration and login input validation
- Secure password hashing
- Duplicate email prevention
- User login
- Signed JWT access token issuance
- JWT expiration configuration
- Consistent authentication error responses

Protected endpoints, resource ownership enforcement,
and project CRUD operations are planned for upcoming
development stages.

## Technology Stack

- Python 3.13
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Alembic
- SQLite
- python-dotenv
- Werkzeug
- PyJWT
- Git and GitHub

## Setup

### Prerequisites

- Python 3.13
- Git

### Local Installation (Windows PowerShell)

Clone the repository:

```powershell
git clone https://github.com/jonrlstockwell/zugix-project-api.git
cd zugix-project-api
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the pinned dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create a local environment configuration file:

```powershell
Copy-Item .env.example .env
```

Generate a unique JWT signing secret:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the JWT_SECRET placeholder in `.env` with
the generated value.

Apply the existing database migrations:

```powershell
python -m flask --app zugix_api db upgrade
```

Start the Flask development server:

```powershell
python -m flask --app zugix_api run
```

The API will be available locally at:

http://127.0.0.1:5000

Stop the development server using Ctrl+C.

## Environment Variables

Local environment settings are stored in `.env`.

This file is excluded from Git because it contains
sensitive configuration values.

The tracked `.env.example` file provides a safe
configuration template.

| Variable | Description | Example |
| --- | --- | --- |
| DATABASE_URL | Database connection URI | sqlite:///dev.db |
| JWT_SECRET | Secret key used to sign JWT access tokens | your-jwt-secret-here |

If DATABASE_URL is not supplied, development mode
falls back to a local SQLite database.

Testing and production configurations require an
explicit database URL. Testing should use a separate
database from development and production.

JWT secrets must be unique to each environment and
must not be committed to version control.

### Authentication Configuration

| Setting | Value |
| --- | --- |
| JWT_ALGORITHM | HS256 |
| JWT_LIFETIME_MINUTES | 30 |

These settings are defined in `zugix_api/config.py`.

## Database Migrations

This project uses Flask-Migrate and Alembic to manage
database schema changes.

The migration directory has already been initialized.

Developers cloning the repository should apply the
existing migrations rather than run `db init` again.

### Generate a Migration

When database models are created or modified:

```powershell
python -m flask --app zugix_api db migrate -m "Describe database changes"
```

Review the generated migration before applying it.

### Apply Migrations

```powershell
python -m flask --app zugix_api db upgrade
```

### Check Current Migration

```powershell
python -m flask --app zugix_api db current
```

### Current Migration Status

The initial migration creates the users table.

Initial revision: `3593eebdefea`

Development database: `instance/dev.db`

The initial migration has been successfully applied
and verified against the local SQLite database.

## Database Models

### User

The User model represents a registered developer.

Table name: `users`

| Field | Type | Constraints |
| --- | --- | --- |
| id | Integer | Primary key |
| email | String(254) | Required, unique |
| password_hash | String(255) | Required |
| created_at | DateTime | Required, database-generated timestamp |

Passwords are stored as hashes rather than plaintext.

Password hashes are never included in API responses.

## Implemented API Endpoints

| Method | Path | Purpose | Access | Success | Errors |
| --- | --- | --- | --- | --- | --- |
| GET | /health | Check API availability | Public | 200 | |
| POST | /auth/register | Register a new user | Public | 201 | 400 |
| POST | /auth/login | Authenticate a user and issue a JWT | Public | 200 | 400, 401, 500 |

## Health Check

### GET /health

Checks whether the API is running.

Example request:

```powershell
curl.exe -i http://127.0.0.1:5000/health
```

Success response: `200 OK`

```json
{
  "status": "ok"
}
```

## User Registration

### POST /auth/register

Creates a new user account.

Request body:

```json
{
  "email": "dev1@example.com",
  "password": "ExamplePassword123!"
}
```

### Registration Validation

- The request body must be a JSON object.
- Email addresses must have a valid basic format.
- Email addresses are normalized to lowercase.
- Email addresses cannot exceed 254 characters.
- Passwords must contain between 8 and 128 characters.
- Passwords cannot contain only whitespace.
- Duplicate email addresses are rejected.
- Passwords are hashed before database storage.

Success response: `201 Created`

Example response:

```json
{
  "id": 1,
  "email": "dev1@example.com",
  "created_at": "2027-01-01T18:56:49"
}
```

### Registration Errors

| Error Code | HTTP Status | Description |
| --- | --- | --- |
| invalid_json | 400 | Request body is not a JSON object |
| invalid_email | 400 | Email is missing or invalid |
| invalid_password | 400 | Password is missing or invalid |
| duplicate_email | 400 | Email is already registered |

## User Login

### POST /auth/login

Authenticates a registered user by validating their
email address and password.

When authentication succeeds, the API generates a
signed JSON Web Token (JWT).

Request body:

```json
{
  "email": "dev1@example.com",
  "password": "ExamplePassword123!"
}
```

Success response: `200 OK`

```json
{
  "token": "[SIGNED_JWT]"
}
```

The response includes a `Cache-Control: no-store`
header to discourage caching of access tokens.

### JWT Claims

| Claim | Description |
| --- | --- |
| sub | Authenticated user's ID represented as a string |
| role | User role, currently set to user |
| exp | Token expiration timestamp |

Tokens are signed using HS256 and expire 30 minutes
after issuance.

The JWT signing secret is loaded from environment
configuration.

JWT request verification and protected routes will
be implemented in a future development stage.

### Login Errors

| Error Code | HTTP Status | Description |
| --- | --- | --- |
| invalid_json | 400 | Request body is not a JSON object |
| invalid_email | 400 | Email is missing or invalid |
| invalid_password | 400 | Password is missing or invalid |
| invalid_credentials | 401 | Email or password is incorrect |
| configuration_error | 500 | Authentication configuration is unavailable |

Unknown email addresses and incorrect passwords return
the same generic authentication error.

Example error response:

```json
{
  "error": {
    "code": "invalid_credentials",
    "message": "Invalid email or password."
  }
}
```

## Planned API Endpoints

| Method | Path | Purpose | Access | Success | Errors |
| --- | --- | --- | --- | --- | --- |
| GET | /auth/profile | Retrieve current user profile | Authenticated | 200 | 401 |
| POST | /projects | Create a project | Authenticated | 201 | 400, 401 |
| GET | /projects | List current user's projects | Authenticated | 200 | 401 |
| GET | /projects/{id} | Retrieve an owned project | Owner only | 200 | 401, 404 |
| PATCH | /projects/{id} | Update an owned project | Owner only | 200 | 400, 401, 404 |
| DELETE | /projects/{id} | Delete an owned project | Owner only | 204 | 401, 404 |

Project records will belong to a single authenticated
user. Users will only be permitted to access and modify
their own projects.

## Manual Verification

The following behaviors have been manually verified:

- Health endpoint returns 200 OK.
- User registration returns 201 Created.
- Invalid registration data is rejected.
- Duplicate email addresses are rejected.
- Passwords are stored as hashes.
- Correct passwords pass hash verification.
- Incorrect passwords fail hash verification.
- Successful login returns 200 OK and a JWT.
- Incorrect passwords return 401 Unauthorized.
- Unknown email addresses return 401 Unauthorized.
- JWT signatures and expiration claims are verified.

### Password Hash Demonstration

A local demonstration script is included to verify
password hashes for an existing development user.

```powershell
python -m scripts.check_password_hash_demo
```

The script prompts for an email address and passwords
without placing passwords in source code.

## Project Structure

```text
zugix-project-api/
├── migrations/
│   ├── versions/
│   ├── alembic.ini
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── scripts/
│   └── check_password_hash_demo.py
├── zugix_api/
│   ├── __init__.py
│   ├── auth.py
│   ├── config.py
│   ├── extensions.py
│   ├── main.py
│   └── models.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

Local environment files, virtual environments, Python
cache files, and database files are excluded from Git.

## Development Roadmap

- [x] Project planning and API contract
- [x] Flask application foundation
- [x] Environment configuration
- [x] Git repository and version control
- [x] Health check endpoint
- [x] User model and database migration
- [x] User registration
- [x] Password hashing and verification
- [x] User login
- [x] JWT issuance
- [ ] JWT request verification
- [ ] Protected user profile endpoint
- [ ] Project database model
- [ ] Project CRUD endpoints
- [ ] Resource ownership enforcement
- [ ] Automated tests
- [ ] Deployment preparation
- [ ] Final project submission

## Author

Jonathan Stockwell

Zugix | BE106 Backend Development Capstone
