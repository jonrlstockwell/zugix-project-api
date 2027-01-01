# Zugix Project API

A RESTful backend API built with Flask, designed to allow
software developers to manage their own portfolio projects.

This project is being developed as part of the BE106
backend development capstone and as a professional
portfolio project for Zugix.

## Project Overview

The Zugix Project API will allow authenticated software
developers to create, view, update, and delete their own
portfolio projects.

Each project will belong to a single authenticated user.
Users will only be permitted to access and modify the
projects they own.

The initial version focuses on authentication, authorization,
resource ownership, CRUD operations, data validation,
persistent storage, and application testing.

Advanced features such as collaboration, shared projects,
and project milestones are deferred to future versions.

## Project Status

Currently in development.

### Implemented Features

- Flask application factory
- Environment-based configuration
- SQLAlchemy database integration
- Flask-Migrate and Alembic migrations
- Public health endpoint
- User model
- User registration
- Email and password validation
- One-way password hashing
- User login
- Signed JWT access tokens
- JWT expiration handling
- Reusable authentication decorator
- Protected user profile endpoint
- Protected profile updates
- User and administrator roles
- Database-backed administrator authorization
- Account isolation
- Consistent HTTP 401 and 403 responses
- Manual authentication security verification

Project resource management will be implemented in
upcoming development stages.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.13 | Backend programming language |
| Flask | Web framework |
| Flask-SQLAlchemy | Database ORM |
| SQLite | Local development database |
| Flask-Migrate | Database migration integration |
| Alembic | Database schema migration management |
| python-dotenv | Environment variable loading |
| PyJWT | JWT creation and validation |
| Werkzeug | Password hashing and verification |
| Git | Version control |
| GitHub | Remote repository hosting |

## Setup

### Prerequisites

- Python 3.13
- Git
- Windows PowerShell
- Visual Studio Code (recommended)

### Local Installation

Clone the repository and navigate to the project folder:

```powershell
git clone https://github.com/jonrlstockwell/zugix-project-api.git
cd zugix-project-api
```

If reviewing Unit 2 before it has been merged into main,
switch to the Unit 2 development branch:

```powershell
git switch unit-2-auth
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

Create a local environment file from the provided template
if one does not already exist:

```powershell
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
}
```

Generate a secure JWT secret:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the JWT_SECRET placeholder in `.env` with the
generated value.

Do not share or commit the generated secret.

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

Verify the server is running by opening another
PowerShell window and executing:

```powershell
curl.exe -i http://127.0.0.1:5000/health
```

Stop the development server using Ctrl+C.

The Flask development server is intended for local
development and is not suitable for production deployment.

### Resuming Development

When returning to an existing local installation:

```powershell
cd $HOME\zugix-project-api
.\.venv\Scripts\Activate.ps1
code .
git status
```

Start the development server when needed:

```powershell
python -m flask --app zugix_api run
```

## Environment Variables

Local environment settings are stored in `.env`.

This file is excluded from Git because it contains
sensitive configuration values.

The tracked `.env.example` file provides a safe
configuration template containing placeholder values.

| Variable | Description | Example |
| --- | --- | --- |
| DATABASE_URL | Database connection URI | sqlite:///dev.db |
| JWT_SECRET | Secret used to sign and verify JWT access tokens | your-jwt-secret-here |
| JWT_LIFETIME_MINUTES | Configurable access token lifetime in minutes | 30 |

Development mode falls back to a local SQLite database
when DATABASE_URL is not supplied.

Testing and production environments require an explicit
database configuration.

A dedicated testing database must be configured before
running tests that create, modify, or delete records.
The current testing configuration does not automatically
guarantee database isolation.

### JWT Configuration

| Setting | Value |
| --- | --- |
| JWT algorithm | HS256 |
| Access token lifetime | 30 minutes by default; environment-configurable |
| Token subject | Authenticated user ID |
| Role claim | User's role at token issuance |

Generate a unique secret for each environment.

Never commit `.env`, real credentials, complete JWT
access tokens, or private signing secrets to Git.

## Database Migrations

The application uses Flask-Migrate and Alembic to manage
database schema changes.

### Existing Migrations

| Revision | Description |
| --- | --- |
| 3593eebdefea | Create users table |
| 3acd7d873627 | Add user role |

The migrations have been successfully applied to the
local SQLite development database.

### Generate a Migration

When database models are created or modified:

```powershell
python -m flask --app zugix_api db migrate -m "Describe database changes"
```

Review the generated migration files before applying them.

### Apply Migrations

```powershell
python -m flask --app zugix_api db upgrade
```

### Check Current Migration

```powershell
python -m flask --app zugix_api db current
```

### View Migration History

```powershell
python -m flask --app zugix_api db history
```

The migrations directory is already initialized and
tracked in Git.

Developers cloning this repository should apply the
existing migrations instead of running `db init` again.

The local development database is stored at:

```text
instance/dev.db
```

Database files and local database backups are excluded
from version control.

## Data Models

### User

The User model is defined in `zugix_api/models.py`.

It represents an authenticated account within the API.

| Field | Type | Constraints |
| --- | --- | --- |
| id | Integer | Primary key |
| email | String(254) | Unique, required |
| password_hash | String(255) | Required |
| created_at | DateTime | Required, database-generated |
| role | String(20) | Required, defaults to user |

Passwords are never intentionally stored in plaintext.

User email addresses are normalized by removing
surrounding whitespace and converting them to lowercase.

The database enforces unique email addresses.

### User Roles

The API currently supports two roles:

| Role | Purpose |
| --- | --- |
| user | Standard authenticated account |
| admin | Administrator privileges |

Newly registered accounts receive the user role by default.

Public registration and profile updates cannot be used
to grant administrator privileges.

Administrator privileges are assigned through trusted
database-side operations during development.

### Project

The Project model is planned for the next major
development stage.

Each project will belong to a single User through an
ownership relationship.

Project descriptions, development status, technologies,
and repository information are intended to support
portfolio project management.

Collaborative ownership and shared projects are outside
the initial project scope.

## API Endpoints

### Implemented Endpoints

| Method | Endpoint | Purpose | Access | Success |
| --- | --- | --- | --- | --- |
| GET | /health | Application health check | Public | 200 |
| POST | /auth/register | Register a user | Public | 201 |
| POST | /auth/login | Authenticate a user | Public | 200 |
| GET | /auth/profile | Retrieve current user | Authenticated | 200 |
| PATCH | /auth/profile | Update current user email | Authenticated | 200 |
| GET | /admin/ping | Verify administrator access | Administrator | 200 |

### Planned Project Endpoints

| Method | Endpoint | Purpose | Access | Success | Errors |
| --- | --- | --- | --- | --- | --- |
| POST | /projects | Create a project | Authenticated | 201 | 400, 401 |
| GET | /projects | List owned projects | Authenticated | 200 | 401 |
| GET | /projects/{id} | Retrieve an owned project | Owner | 200 | 401, 404 |
| PATCH | /projects/{id} | Update an owned project | Owner | 200 | 400, 401, 404 |
| DELETE | /projects/{id} | Delete an owned project | Owner | 204 | 401, 404 |

Project endpoints are planned and are not yet implemented.

## Health Endpoint

### GET /health

Returns the application health status.

Example request:

```powershell
curl.exe -i http://127.0.0.1:5000/health
```

Example response:

```json
{
    "status": "ok"
}
```

Success status:

```text
200 OK
```

The health endpoint does not require authentication.

## Authentication

Authentication is implemented in `zugix_api/auth.py`
using a Flask Blueprint.

### User Registration

#### POST /auth/register

Creates a new user account.

Example request body:

```json
{
    "email": "developer@example.com",
    "password": "ExamplePassword123!"
}
```

Registration validates that:

- The request contains a JSON object.
- The email address has a valid basic format.
- The email address does not exceed 254 characters.
- The password contains between 8 and 128 characters.
- The password is not empty or whitespace-only.
- The email address is not already registered.

Passwords are hashed using Werkzeug's
generate_password_hash function before storage.

Example successful response:

```json
{
    "id": 1,
    "email": "developer@example.com",
    "created_at": "2027-01-01T18:56:49"
}
```

Success status:

```text
201 Created
```

Possible errors:

| Code | HTTP Status |
| --- | --- |
| invalid_json | 400 |
| invalid_email | 400 |
| invalid_password | 400 |
| duplicate_email | 400 |

The response does not expose the user's password hash.

### User Login

#### POST /auth/login

Authenticates an existing user using their email
address and password.

Example request body:

```json
{
    "email": "developer@example.com",
    "password": "ExamplePassword123!"
}
```

The submitted password is verified using Werkzeug's
check_password_hash function.

When authentication succeeds, the API issues a signed
JWT access token.

Example response:

```json
{
    "token": "<JWT access token>"
}
```

Success status:

```text
200 OK
```

Possible errors:

| Code | HTTP Status |
| --- | --- |
| invalid_json | 400 |
| invalid_email | 400 |
| invalid_password | 400 |
| invalid_credentials | 401 |
| configuration_error | 500 |

Incorrect passwords and nonexistent accounts return
the same generic invalid_credentials response.

Example:

```json
{
    "error": {
        "code": "invalid_credentials",
        "message": "Invalid email or password."
    }
}
```

Successful login responses use Cache-Control: no-store.

## JSON Web Tokens

JWT access tokens are signed using HS256 and the
configured JWT_SECRET.

The default token lifetime is 30 minutes.

The access token includes:

- sub: authenticated user ID represented as a string
- role: user's role at the time of token issuance
- exp: token expiration timestamp

The JWT signature allows the server to detect
unauthorized token modification.

JWT payloads are encoded, not encrypted. Sensitive
information such as passwords and signing secrets must
never be included in them.

### Authentication Header

Protected endpoints require a Bearer token:

```text
Authorization: Bearer <access-token>
```

The reusable authentication decorator verifies:

- Authorization header structure
- Bearer authentication scheme
- JWT signature
- JWT expiration
- Required JWT claims
- Valid user ID in the subject claim

The authenticated user ID is assigned to Flask's
request-scoped `g.current_user_id`.

Protected handlers use that identity to retrieve
the authenticated user's database record.

### Missing, Invalid, and Expired Tokens

| Error Code | HTTP Status | Meaning |
| --- | --- | --- |
| unauthorized | 401 | Authentication is missing or identity cannot be established |
| invalid_token | 401 | Token is malformed or invalid |
| token_expired | 401 | Token has expired |

Expired tokens require the user to log in again.

The current implementation does not include refresh
tokens or a token revocation system.

## User Profile

### GET /auth/profile

Retrieves the currently authenticated user's profile.

The user is identified through the verified JWT rather
than a client-supplied user ID.

Example request:

```powershell
curl.exe -i http://127.0.0.1:5000/auth/profile -H "Authorization: Bearer $token"
```

Example response:

```json
{
    "id": 1,
    "email": "developer@example.com",
    "created_at": "2027-01-01T18:56:49"
}
```

Success status:

```text
200 OK
```

Profile responses do not expose password hashes,
signing secrets, or JWTs.

### PATCH /auth/profile

Allows an authenticated user to update their own email
address.

Example request body:

```json
{
    "email": "updated@example.com"
}
```

Only the email field may be updated.

The API rejects attempts to modify protected or
unsupported fields, including:

- id
- role
- password_hash
- created_at

Email updates are normalized and validated using the
same basic rules as registration.

Duplicate email addresses are rejected.

Submitting the user's existing email address is treated
as a successful unchanged update.

Success status:

```text
200 OK
```

Possible errors:

| Code | HTTP Status |
| --- | --- |
| invalid_json | 400 |
| invalid_fields | 400 |
| invalid_email | 400 |
| duplicate_email | 400 |
| unauthorized | 401 |
| invalid_token | 401 |
| token_expired | 401 |

Profile responses use Cache-Control: no-store.

Email confirmation, password changes, and additional
verification for sensitive account updates are reserved
for future enhancements.

## Administrator Authorization

Administrator authorization is implemented in
`zugix_api/admin.py`.

### GET /admin/ping

Provides an administrator-only endpoint for verifying
role-based access control.

The endpoint requires a valid JWT and retrieves the
authenticated user's current role from the database.

Administrator authorization does not rely solely on the
role claim contained in the JWT.

Example successful response:

```json
{
    "status": "ok",
    "role": "admin"
}
```

Success status:

```text
200 OK
```

Possible errors:

| Code | HTTP Status |
| --- | --- |
| unauthorized | 401 |
| invalid_token | 401 |
| token_expired | 401 |
| forbidden | 403 |

If administrator privileges are removed from a user,
the administrator endpoint denies further access
even if the user's existing JWT still contains an
administrator role claim.

Removing administrator privileges does not revoke
the JWT itself. The token may remain usable for
ordinary authenticated endpoints until expiration.

## HTTP Error Handling

The API uses a consistent nested JSON error structure
for implemented validation and authentication failures.

Example:

```json
{
    "error": {
        "code": "invalid_credentials",
        "message": "Invalid email or password."
    }
}
```

### HTTP Status Codes

| Status | Meaning |
| --- | --- |
| 200 OK | Request completed successfully |
| 201 Created | New resource created |
| 204 No Content | Successful operation without a response body |
| 400 Bad Request | Invalid input or request data |
| 401 Unauthorized | Valid authentication is required |
| 403 Forbidden | Authenticated caller lacks permission |
| 404 Not Found | Requested resource is unavailable |
| 500 Internal Server Error | Server-side failure |

The 204 and project-specific 404 responses will be
implemented during project CRUD development.

### Authentication vs. Authorization

Authentication establishes the identity of the caller.

Authorization determines whether that caller is
permitted to perform the requested operation.

HTTP 401 Unauthorized indicates that a valid
authenticated identity could not be established.

HTTP 403 Forbidden indicates that the caller has
been authenticated but lacks the required permission.

For future project endpoints, inaccessible projects
will generally return 404 to avoid exposing the
existence of resources belonging to other users.

## Manual Verification

The application has been manually tested using:

- Windows PowerShell
- curl.exe
- Flask test client
- Python scripts
- Read-only SQLite database inspection
- Werkzeug password verification
- PyJWT signature and expiration verification

### User Registration Verification

| Test | Expected Result | Status |
| --- | --- | --- |
| Valid registration | 201 Created | Passed |
| Missing JSON object | 400 Bad Request | Passed |
| Invalid email | 400 Bad Request | Passed |
| Invalid password | 400 Bad Request | Passed |
| Duplicate email | 400 Bad Request | Passed |
| Password stored as hash | True | Passed |
| Password hash excluded from response | True | Passed |

### Login Verification

| Test | Expected Result | Status |
| --- | --- | --- |
| Correct credentials | 200 OK | Passed |
| Incorrect password | 401 Unauthorized | Passed |
| Nonexistent account | 401 Unauthorized | Passed |
| JWT signature verification | Valid | Passed |
| JWT expiration claim | Present | Passed |
| JWT role claim | Present | Passed |

### Protected Endpoint Verification

| Test | Expected Result | Status |
| --- | --- | --- |
| Valid Bearer token | 200 OK | Passed |
| Missing token | 401 Unauthorized | Passed |
| Tampered token | 401 Unauthorized | Passed |
| Incorrect authorization scheme | 401 Unauthorized | Passed |
| Expired token | 401 Unauthorized | Passed |

### JWT Expiration Verification

The token lifetime was temporarily reduced to one
minute for a controlled development test.

A newly issued token successfully accessed the
protected profile endpoint.

After waiting 75 seconds, the same token was rejected
with the token_expired error and HTTP 401.

The normal token lifetime was restored to 30 minutes
following the expiration test.

The final configuration was verified before committing
and pushing the implementation.

### Profile Update and Account Isolation

Two separate development accounts were created to
verify authenticated profile ownership.

| Test | Expected Result | Status |
| --- | --- | --- |
| User A retrieves own profile | 200 | Passed |
| User B retrieves own profile | 200 | Passed |
| User A updates own email | 200 | Passed |
| User B updates own email | 200 | Passed |
| Email normalization | Normalized | Passed |
| Query parameter attempts to select another user | Own profile returned | Passed |
| Attempt to update another user's ID | 400 | Passed |
| Attempt to use another user's email | 400 | Passed |
| Attempt to modify role | 400 | Passed |
| Invalid email update | 400 | Passed |
| Unauthenticated profile update | 401 | Passed |

Both accounts were retrieved again after testing
to confirm their identities and account data
remained isolated.

### Role-Based Authorization Verification

| Test | Expected Result | Status |
| --- | --- | --- |
| Missing token on admin endpoint | 401 | Passed |
| Regular user on admin endpoint | 403 | Passed |
| Administrator on admin endpoint | 200 | Passed |
| Regular user attempts role escalation | 400 | Passed |
| Regular user accesses own profile | 200 | Passed |
| Demoted administrator uses existing JWT | 403 | Passed |

A development test account was temporarily promoted
to administrator to verify role-based access.

The account was then returned to the standard user role.

The same previously issued administrator JWT was
retested and correctly denied access after demotion.

All three existing development accounts were confirmed
to have the regular user role following the test.

### Authentication and Authorization Audit

All protected routes were manually audited to verify
consistent authentication and authorization behavior.

The audit used missing tokens, tampered tokens, and
a valid regular-user access token.

| Endpoint | Missing Token | Invalid Token | Valid Regular User Token |
| --- | --- | --- | --- |
| GET /auth/profile | 401 unauthorized | 401 invalid_token | 200 OK |
| PATCH /auth/profile | 401 unauthorized | 401 invalid_token | 200 OK |
| GET /admin/ping | 401 unauthorized | 401 invalid_token | 403 forbidden |

The valid PATCH request used the user's existing
email address, confirming that an unchanged profile
update returns 200 without modifying account data.

The public health endpoint continued to return 200 OK.

All nine protected-route audit cases returned the
expected HTTP status and response body.

### Authentication Security Challenge

A security verification challenge was completed on
January 1, 2027, to evaluate password storage,
credential verification, and protected endpoint access.

#### Password Storage Verification

The local SQLite database was inspected in read-only
mode without modifying existing records or exposing
complete stored password hashes.

The users table contained the following columns:

- id
- email
- password_hash
- created_at
- role

There was no plaintext password column.

| Verification | Result |
| --- | --- |
| Password hash column exists | True |
| Plaintext password column exists | False |
| Password hashing algorithm | scrypt |
| Scrypt parameters | 32768:8:1 |
| Stored hash length for tested account | 162 characters |
| Stored value differs from plaintext | True |
| Correct password accepted | True |
| Incorrect password accepted | False |

Passwords are processed using Werkzeug's one-way
password hashing functions.

The login endpoint verifies submitted passwords against
the stored hash rather than storing or comparing
plaintext passwords in the database.

#### Authentication Failure Testing

Fresh authentication requests were tested using
curl.exe and Windows PowerShell.

| Test | Expected Status | Actual Status | Result |
| --- | --- | --- | --- |
| Public health check | 200 | 200 | Passed |
| Login with incorrect password | 401 | 401 | Passed |
| Login with nonexistent user | 401 | 401 | Passed |
| Login with correct password | 200 | 200 | Passed |
| Profile with valid JWT | 200 | 200 | Passed |
| Profile without JWT | 401 | 401 | Passed |

Incorrect passwords and nonexistent accounts returned
the same HTTP status and JSON error response:

```json
{
    "error": {
        "code": "invalid_credentials",
        "message": "Invalid email or password."
    }
}
```

Using identical error responses prevents the response
body and HTTP status from directly revealing whether
an account exists.

Successful authentication returned a three-segment JWT
that was subsequently accepted by the protected profile
endpoint.

Actual access tokens, complete password hashes, and
signing secrets were not included in the recorded
challenge evidence.

#### Challenge Conclusion

All tested authentication security cases returned
the expected results.

The challenge verified one-way password storage for
the tested account, correct password verification,
rejection of incorrect credentials, and authenticated
access to protected resources.

Storing passwords as one-way hashes allows the API
to verify submitted passwords without retaining
their original readable values.

Plaintext password storage would directly expose users'
passwords if the database were compromised.

These manual tests verify the specified behaviors but
do not constitute a comprehensive security audit.

Rate limiting, authentication timing analysis, and
additional production security controls remain
future enhancements.

### Unit 2 Review and Final Security Verification

The Unit 2 users and authentication assessment was
successfully completed on January 1, 2027.

All ten assessment questions received credit, and the
final feedback identified no remaining recurring
weaknesses.

Following the review, JWT expiration configuration
was enhanced to support environment-based overrides.

#### JWT Configuration Verification

| Verification | Expected | Actual | Result |
| --- | --- | --- | --- |
| Default token lifetime | 30 minutes | 30 minutes | Passed |
| Environment override | 5 minutes | 5 minutes | Passed |
| Restored default | 30 minutes | 30 minutes | Passed |

JWT_LIFETIME_MINUTES is read from the environment and
defaults to 30 minutes when no override is supplied.

Non-positive configuration values are rejected.

#### Stored Hash Reuse Verification

A stored password hash belonging to a disposable
development test account was retrieved internally
using a read-only database connection.

The complete hash was not displayed or committed.

| Verification | Actual Result |
| --- | --- |
| Stored hash retrieved | True |
| Stored hash length | 162 characters |
| Stored hash accepted by Werkzeug as password | False |
| API login using stored hash | 400 Bad Request |
| API error code | invalid_password |
| JWT issued using stored hash | False |
| Normal login | Successful |
| Protected profile response | 200 OK |
| Password hash exposed | False |
| Plaintext password exposed | False |
| Public health endpoint | 200 OK |

The API rejected the stored hash because its length
exceeded the current password input limit.

Independent Werkzeug verification also confirmed that
the stored hash could not be used as the original
password.

The successful profile response contained only
created_at, email, and id.

All final authentication verification tests passed.

### Password Hash Demonstration

A reusable password verification demonstration script
is included in the repository.

Run the script from the project root:

```powershell
python -m scripts.check_password_hash_demo
```

The script prompts for an existing test user email,
a correct password, and an incorrect password.

It verifies both submitted passwords against the
stored hash without displaying the hash or passwords.

Expected results:

```text
Correct password: True
Incorrect password: False
```

## Security Considerations

The project currently implements the following controls:

- One-way password hashing using Werkzeug
- Unique email constraints
- Basic input validation
- Signed and expiring JWT access tokens
- Configurable JWT signing secrets
- Bearer token validation
- Protected account endpoints
- Restricted profile update fields
- Database-backed authorization checks
- Consistent authentication failure responses
- Cache-Control: no-store on sensitive responses
- Git exclusions for private configuration and databases

These controls provide the authentication and
authorization foundation for the term project.

The application is not yet considered production-ready.

Additional production security enhancements may include:

- HTTPS and production WSGI deployment
- Login rate limiting
- Authentication timing analysis
- Email verification
- Reauthentication for sensitive account changes
- Token refresh and revocation
- Bearer authentication challenge headers
- Centralized error handling
- Security event logging
- Automated security and regression testing

## Project Structure

```text
zugix-project-api/
|
|-- .env.example
|-- .gitignore
|-- README.md
|-- requirements.txt
|
|-- migrations/
|   |-- README
|   |-- alembic.ini
|   |-- env.py
|   |-- script.py.mako
|   |
|   `-- versions/
|       |-- 3593eebdefea_create_users_table.py
|       `-- 3acd7d873627_add_user_role.py
|
|-- scripts/
|   `-- check_password_hash_demo.py
|
`-- zugix_api/
    |-- __init__.py
    |-- admin.py
    |-- auth.py
    |-- config.py
    |-- extensions.py
    |-- main.py
    `-- models.py
```

Local-only resources such as `.env`, `.venv`,
`instance/dev.db`, and Python cache directories are
excluded from Git.

## Development Roadmap

### Unit 1 - Project Foundation

- [x] Define project scope
- [x] Identify core resource and ownership rules
- [x] Plan REST API endpoints
- [x] Create Python virtual environment
- [x] Install and pin project dependencies
- [x] Create Flask application factory
- [x] Configure development environments
- [x] Configure database extensions
- [x] Implement public health endpoint
- [x] Initialize Git repository
- [x] Configure GitHub remote
- [x] Document local development setup
- [x] Verify Flask application foundation
- [x] Complete Unit 1 review

### Unit 2 - Authentication and Authorization

- [x] Create User model
- [x] Initialize database migrations
- [x] Generate and apply users table migration
- [x] Implement user registration
- [x] Validate registration input
- [x] Hash and verify passwords
- [x] Implement user login
- [x] Generate signed JWT access tokens
- [x] Implement reusable authentication decorator
- [x] Implement protected profile endpoint
- [x] Handle missing and invalid access tokens
- [x] Handle expired access tokens
- [x] Implement protected profile updates
- [x] Verify account isolation
- [x] Add user role database field
- [x] Implement administrator authorization
- [x] Verify administrator privilege removal
- [x] Authentication and authorization status-code audit
- [x] Authentication security challenge and credential rejection verification
- [x] Configure JWT lifetime through environment variables
- [x] Verify stored-hash credential rejection
- [x] Verify profile responses exclude password data
- [x] Complete Unit 2 review

### Upcoming Development

- [ ] Define Project model
- [ ] Implement User-to-Project ownership relationship
- [ ] Generate and apply project database migrations
- [ ] Implement project creation
- [ ] Implement project listing
- [ ] Implement individual project retrieval
- [ ] Implement project updates
- [ ] Implement project deletion
- [ ] Enforce project ownership
- [ ] Validate project input
- [ ] Implement automated tests
- [ ] Verify authentication and CRUD integration
- [ ] Complete API documentation
- [ ] Prepare application for deployment
- [ ] Complete final project submission

## Version Control

The project uses Git and GitHub for version control.

Development is organized into branches representing
major implementation stages.

| Branch | Purpose |
| --- | --- |
| main | Reviewed project milestones |
| unit-1-setup | Initial application foundation |
| unit-2-auth | Authentication and authorization development |

Completed unit branches are merged into main following
successful review and verification.

Repository:

https://github.com/jonrlstockwell/zugix-project-api

## Author

Jonathan Stockwell

Zugix

BE106 - Backend Development Capstone

AAS in AI Software Engineering
