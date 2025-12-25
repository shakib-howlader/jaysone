# Jaysone - Onboarding Backend

A Django-based REST API for managing user onboarding, including personal details, work history, education records, and document uploads.

## Features
- **Secure PII Handling**: Sensitive fields (PAN, Aadhaar, Bank Details) are encrypted at rest using custom field implementations.
- **RESTful API**: Built with Django Rest Framework (DRF).
- **Authentication**: Token-based authentication system.
- **Modular Architecture**: Clean separation of Models, Views, and Serializers.
- **UUIDs**: Uses UUIDs for primary keys to ensure scalability and security.

## API Documentation
> **[Click here for detailed API Documentation & Testing Guide](./API_DOCUMENTATION.md)**

The API includes auto-generated interactive documentation:
- **Swagger UI**: `http://127.0.0.1:8000/api/docs/`
- **ReDoc**: `http://127.0.0.1:8000/api/redoc/`
- **Postman**: Import `schema.yaml` from the project root.

## Tech Stack
- **Framework**: Django 5.x, Django Rest Framework
- **Database**: PostgreSQL (configured via env), SQLite (default)
- **Language**: Python 3.10+

## Prerequisites
- Python 3.x installed
- PostgreSQL (optional, defaults to SQLite if not configured)

## Local Setup

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <repository-url>
    cd jaysone
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    # Windows:
    .\venv\Scripts\activate
    # Linux/Mac:
    source venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Environment Configuration**:
    Create a `.env` file in the root directory (same level as `manage.py`) with the following keys:
    ```env
    DB_NAME=your_db_name
    DB_USER=your_db_user
    DB_PASSWORD=your_db_password
    DB_HOST=localhost
    DB_PORT=5432
    ```
    *(Note: If these are not provided, the project may default to SQLite depending on your settings configuration, but `settings.py` currently looks for these env vars for Postgres.)*

5.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```

6.  **Create Superuser**:
    ```bash
    python manage.py createsuperuser
    ```

7.  **Run Development Server**:
    ```bash
    python manage.py runserver
    ```
    The API will be available at `http://127.0.0.1:8000/`.


## Project Structure
```text
jaysone/
├── jaysone/            # Project settings & configuration
├── onboarding/         # Main application app
│   ├── models/         # Database models (split by domain)
│   ├── views/          # API Views (split by domain)
│   ├── serializers/    # DRF Serializers
│   ├── services/       # Business logic
│   └── utils/          # Encryption & helpers
├── manage.py
└── requirements.txt
```
