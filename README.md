# Zugix Project API

A RESTful backend API built with Flask, designed to allow
software developers to securely manage their own projects.

This project is being developed as part of the BE106
backend development capstone and as a professional
portfolio project for Zugix.

## Project Status

The Flask application factory, configuration classes,
database extensions, health endpoint, User model, and
initial database migration are implemented.

Authentication endpoints and project CRUD operations
are planned for upcoming development stages.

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
| JWT_SECRET | Secret key used to sign and verify JWT access tokens | your-jwt-secret-here |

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

Passwords will be stored as secure hashes rather than
plaintext.

User registration, login, and JWT-based authentication
will be implemented in upcoming development stages.