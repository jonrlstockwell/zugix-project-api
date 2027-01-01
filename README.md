# Zugix Project API

A RESTful backend API built with Flask, designed to allow
software developers to securely manage their own projects.

This project is being developed as part of the BE106
backend development capstone and as a professional
portfolio project for Zugix.

## Project Status

The following components are implemented:

- Flask application factory
- Development, testing, and production configuration classes
- Environment-based configuration
- SQLAlchemy database integration
- Flask-Migrate database migrations
- Health-check endpoint
- User database model
- User registration endpoint
- Email and password validation
- Password hashing
- Duplicate email prevention
- Consistent registration error responses

User login, JWT authorization, protected profile access,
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
- PyJWT (installed for upcoming token authentication)
- Git and GitHub

## Setup

### Prerequisites

- Python 3.13
- Git

### Local Installation (Windows PowerShell)

Clone the repository and navigate to the project folder:

```powershell
git clone https://github.com/jonrlstockwell/zugix-project-api.git
cd zugix-project-api
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the pinned project dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create a local environment file from the provided template:

```powershell
Copy-Item .env.example .env
```

Generate a unique JWT secret:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the JWT secret placeholder in `.env` with the
generated value before running the application.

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

### Verify the Health Endpoint

Open a second PowerShell window and run:

```powershell
curl.exe -i http://127.0.0.1:5000/health
```

The expected HTTP status is `200 OK` with the following
JSON response:

```json
{
    "status": "ok"
}
```

Stop the development server using Ctrl+C.

## Environment Variables

Local environment settings are stored in `.env`.
This file is excluded from Git because it contains
sensitive configuration values.

The tracked `.env.example` file provides a safe
template containing placeholder values.

| Variable | Description | Example |
| --- | --- | --- |
| DATABASE_URL | Database connection URI | sqlite:///dev.db |
| JWT_SECRET | Secret key intended for signing and verifying JWT access tokens | your-jwt-secret-here |

If DATABASE_URL is not supplied, development mode falls
back to a local SQLite database.

Testing and production environments require an
explicit DATABASE_URL.

Use a unique, securely generated JWT secret for each
environment.

Never commit `.env`, real credentials, or private JWT
secrets to version control.

## Database Migrations

This project uses Flask-Migrate and Alembic to manage
database schema changes over time.

### Initialize Migrations

Migration infrastructure has already been initialized
for this project.

The following command is documented for reference and
should not be run again on an existing clone:

```powershell
python -m flask --app zugix_api db init
```

### Generate a Migration

When database models are created or modified, generate
a migration describing the schema changes:

```powershell
python -m flask --app zugix_api db migrate -m "Describe database changes"
```

Review the generated migration files before applying them.

### Apply Migrations

Update the configured database:

```powershell
python -m flask --app zugix_api db upgrade
```

Developers cloning the project should apply the existing
migrations rather than initialize a new migration directory.

### Verify Migration Status

Check the currently applied migration:

```powershell
python -m flask --app zugix_api db current
```

Migration files are tracked in Git. Local database files
are excluded from version control.

### Current Migration Status

Flask-Migrate is configured, and the initial migration
creates the users table.

Initial migration revision: `3593eebdefea`

The initial migration has been successfully applied and
verified against the local SQLite development database
located at `instance/dev.db`.

## Database Models

### User

The User model provides the database foundation for
email-based authentication.

| Field | Type | Constraints |
| --- | --- | --- |
| id | Integer | Primary key |
| email | String(254) | Unique, not nullable |
| password_hash | String(255) | Not nullable |
| created_at | DateTime | Not nullable, automatic creation timestamp |

Passwords are stored as hashes rather than plaintext.

User registration is implemented with email validation,
password hashing, and duplicate email prevention.

User login and JWT-based authentication will be
implemented in upcoming development stages.

## API Endpoints

### Implemented Endpoints

| Method | Endpoint | Purpose | Access | Success |
| --- | --- | --- | --- | --- |
| GET | /health | Verify API availability | Public | 200 OK |
| POST | /auth/register | Register a new user | Public | 201 Created |

### Planned Endpoints

| Method | Endpoint | Purpose | Access | Success |
| --- | --- | --- | --- | --- |
| POST | /auth/login | Authenticate a user | Public | 200 OK |
| GET | /auth/profile | Retrieve the current user's profile | Authenticated | 200 OK |
| POST | /projects | Create a project | Authenticated | 201 Created |
| GET | /projects | List the user's projects | Authenticated | 200 OK |
| GET | /projects/{id} | Retrieve a project | Owner only | 200 OK |
| PATCH | /projects/{id} | Update a project | Owner only | 200 OK |
| DELETE | /projects/{id} | Delete a project | Owner only | 204 No Content |

Planned endpoints are not yet implemented.

## Health Check

### GET /health

Verifies that the API is running and can respond to
HTTP requests.

Success status: `200 OK`

Response:

```json
{
    "status": "ok"
}
```

## User Registration

### POST /auth/register

Creates a new user account.

Authentication is not required.

### Request Body

```json
{
    "email": "developer@example.com",
    "password": "ExamplePassword123!"
}
```

### Validation Rules

- The request body must be a valid JSON object.
- Email is required and must be a string.
- Email must match a basic email address format.
- Email must not exceed 254 characters.
- Email is normalized by removing surrounding whitespace
  and converting it to lowercase.
- Email must be unique.
- Password is required and must be a string.
- Password must contain between 8 and 128 characters.
- Whitespace-only passwords are rejected.
- Passwords are hashed before being stored.

### Successful Response

Status: `201 Created`

Example:

```json
{
    "id": 1,
    "email": "developer@example.com",
    "created_at": "2027-01-01T18:56:49"
}
```

Passwords and password hashes are never included in
registration responses.

### Error Responses

Registration validation errors return
`400 Bad Request`.

| Error Code | Description |
| --- | --- |
| invalid_json | Missing, malformed, or non-object JSON |
| invalid_email | Missing or invalid email address |
| invalid_password | Missing or invalid password |
| duplicate_email | Email address is already registered |

Registration errors use a consistent JSON format:

```json
{
    "error": {
        "code": "invalid_email",
        "message": "A valid email address is required."
    }
}
```

Duplicate email example:

```json
{
    "error": {
        "code": "duplicate_email",
        "message": "That email address is already registered."
    }
}
```

### Test Registration (Windows PowerShell)

With the development server running, open a second
PowerShell window and run:

```powershell
@{email="developer@example.com"; password="ExamplePassword123!"} | ConvertTo-Json -Compress | curl.exe -i -X POST http://127.0.0.1:5000/auth/register -H "Content-Type: application/json" --data-binary "@-"
```

Use disposable development credentials for testing.

The first successful registration returns `201 Created`.
Repeating the same registration returns `400 Bad Request`
with the duplicate_email error code.

## Project Structure

```text
zugix-project-api/
├── migrations/
│   ├── versions/
│   │   └── 3593eebdefea_create_users_table.py
│   ├── alembic.ini
│   ├── env.py
│   ├── README
│   └── script.py.mako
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

## Development Workflow

Development follows a feature-branch workflow:

1. Create a branch from the stable main branch.
2. Implement the required functionality.
3. Run the development server.
4. Verify endpoint behavior with real HTTP requests.
5. Review changes and test results.
6. Commit changes with a descriptive message.
7. Push the feature branch to GitHub.
8. Merge completed development units into main.

Sensitive configuration, virtual environments,
Python cache files, and local databases are excluded
from version control.

## Development Roadmap

- [x] Project planning and API endpoint design
- [x] Python virtual environment and dependencies
- [x] Flask application factory
- [x] Environment-based configuration
- [x] Git and GitHub setup
- [x] Health-check endpoint
- [x] Database migration infrastructure
- [x] User database model
- [x] User registration endpoint
- [x] Registration validation and password hashing
- [ ] User login endpoint
- [ ] JWT generation and verification
- [ ] Protected user profile endpoint
- [ ] Project database model
- [ ] Project CRUD endpoints
- [ ] Resource ownership enforcement
- [ ] Automated API testing
- [ ] Docker containerization
- [ ] Public deployment
- [ ] Production security review

## Author

Jonathan Stockwell

Developed as part of the BE106 backend development
capstone and the Zugix professional development portfolio.