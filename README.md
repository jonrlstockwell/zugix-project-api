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
- JWT signature and expiration verification
- Reusable authentication decorator
- Protected user profile endpoint
- Consistent authentication error responses

Project models, resource ownership enforcement, and
project CRUD operations are planned for upcoming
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
| JWT_SECRET | Secret key used to sign and verify JWT access tokens | your-jwt-secret-here |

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
| GET | /auth/profile | Retrieve the current user's profile | Authenticated | 200 | 401, 500 |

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
  "email": "developer@example.com",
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
  "email": "developer@example.com",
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
  "email": "developer@example.com",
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

## Route Protection

The `require_auth` decorator is defined in
`zugix_api/auth.py`.

Protected routes require an Authorization header
containing a valid Bearer access token.

```http
Authorization: Bearer [SIGNED_JWT]
```

The decorator performs the following checks before
allowing the protected route to execute:

1. Reads the Authorization header.
2. Validates the Bearer authentication scheme.
3. Verifies the JWT signature using the configured
   secret and algorithm.
4. Requires the sub and exp claims.
5. Verifies the token has not expired.
6. Validates and converts the subject to an integer
   user ID.
7. Stores the authenticated user ID in
   `g.current_user_id`.

Missing, malformed, expired, or invalid tokens
receive a 401 Unauthorized response.

The protected route is not executed when token
authentication fails.

The decorator uses Flask's request-local context
to make the authenticated identity available to
the protected view.

Resource ownership authorization will be implemented
separately when the project endpoints are created.

## User Profile

### GET /auth/profile

Returns the currently authenticated user's profile.

Authentication is required.

The endpoint uses the verified JWT subject to retrieve
the User record from the database.

If the identified user does not exist, the API returns
401 Unauthorized.

### Example Request

Obtain an access token from `POST /auth/login` and
store it in a local PowerShell variable named `$token`.

```powershell
curl.exe -i http://127.0.0.1:5000/auth/profile -H "Authorization: Bearer $token"
```

Success response: `200 OK`

```json
{
  "id": 1,
  "email": "developer@example.com",
  "created_at": "2027-01-01T18:56:49"
}
```

The endpoint returns only the user's ID, email
address, and creation timestamp.

Passwords and password hashes are never returned.

The response includes a `Cache-Control: no-store`
header.

### Profile Errors

| Error Code | HTTP Status | Description |
| --- | --- | --- |
| unauthorized | 401 | Missing or incorrect authorization header, or user does not exist |
| invalid_token | 401 | Invalid JWT signature, format, or claims |
| token_expired | 401 | Access token has expired and the user must log in again |
| configuration_error | 500 | Authentication configuration is unavailable |

## Token Expiry and Rejection

Access tokens expire 30 minutes after issuance.

The authentication decorator distinguishes expired
tokens from other invalid tokens while maintaining
a consistent JSON error structure.

### Expired Token Response

HTTP status: `401 Unauthorized`

```json
{
  "error": {
    "code": "token_expired",
    "message": "Access token has expired. Please log in again."
  }
}
```

### Invalid Token Response

HTTP status: `401 Unauthorized`

```json
{
  "error": {
    "code": "invalid_token",
    "message": "Access token is invalid."
  }
}
```

The decorator catches ExpiredSignatureError before
InvalidTokenError so expired tokens receive a
specific authentication error.

### Stateless Authentication

Token expiration limits the amount of time that a
captured or stolen access token can be reused.

The API does not currently maintain a token
revocation list or server-side session state.

Removing a token from a client does not immediately
invalidate other copies of that token.

Immediate token revocation would require additional
server-side mechanisms or signing key rotation.

### Expiration Verification

Token expiration was manually tested by temporarily
reducing the token lifetime to one minute.

The same token successfully accessed the protected
profile endpoint before expiration and was rejected
after waiting 75 seconds.

The standard 30-minute configuration was restored
following the experiment.

| Test | Expected Result | Observed Result |
| --- | --- | --- |
| Fresh token | 200 OK | 200 OK |
| Tampered token | 401 invalid_token | 401 invalid_token |
| Expired token | 401 token_expired | 401 token_expired |
| Missing token | 401 unauthorized | 401 unauthorized |
| Public health endpoint | 200 OK | 200 OK |

## Planned API Endpoints

| Method | Path | Purpose | Access | Success | Errors |
| --- | --- | --- | --- | --- | --- |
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
- JWT signatures and expiration claims are verified
  during token decoding.
- Missing authorization headers return 401.
- Tampered JWT signatures return 401.
- Incorrect authorization schemes return 401.
- Valid JWTs allow access to the protected profile.
- Profile responses exclude sensitive password data.
- Public endpoints remain accessible without a token.

### Protected Route Verification

| Test | Expected Status | Observed Status |
| --- | --- | --- |
| Profile without token | 401 | 401 |
| Profile with tampered token | 401 | 401 |
| Profile with valid token | 200 | 200 |
| Profile with incorrect authorization scheme | 401 | 401 |
| Public health endpoint | 200 | 200 |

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
- [x] JWT request verification
- [x] Reusable authentication decorator
- [x] Protected user profile endpoint
- [x] Expired token rejection
- [x] Distinct authentication failure responses
- [ ] Project database model
- [ ] Project CRUD endpoints
- [ ] Resource ownership enforcement
- [ ] Automated tests
- [ ] Deployment preparation
- [ ] Final project submission

## Author

Jonathan Stockwell

Zugix | BE106 Backend Development Capstone
