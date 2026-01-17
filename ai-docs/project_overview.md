# yabe - Appointment Scheduler Project

## Repository Status
This documentation covers the code found in the `develop` branch of the repository.
- **Discrepancy**: The root `README.md` describes a "Blog Example", but the code is an "Appointment Scheduler".
- **Modifications**: The following changes were applied to the legacy code to make it functional and secure:
  - Updated deprecated `flask.ext` imports to modern `flask_*` packages.
  - Replaced hardcoded `SECRET_KEY` with environment variable support.
  - Fixed relative imports.
  - Removed `Flask-Script` dependency in favor of native Flask execution.
  - Updated `WTForms` usage (`TextField` to `StringField`, `required` to `DataRequired`).

## Overview
`yabe` is a Flask-based web application that allows users to manage appointments. It includes features for creating, listing, editing, and deleting appointments, as well as user authentication.

## Tech Stack
- **Language**: Python
- **Web Framework**: Flask
- **Database**: SQLite (via SQLAlchemy)
- **Forms**: WTForms
- **Template Engine**: Jinja2 (default with Flask)
- **ORM**: Flask-SQLAlchemy
- **Extensions**: Flask-Login

## Project Structure

```
.
├── manage.py           # Entry point for the application
├── yabe/               # Main application package
│   ├── __init__.py     # App initialization and configuration
│   ├── models.py       # Database models (User, Appointment)
│   ├── views.py        # Request handlers and routes
│   ├── form.py         # Form definitions (WTForms)
│   ├── templates/      # HTML templates
│   └── ...
├── README.md           # Project readme
└── LICENSE             # License file
```

## Data Models

### User
Represents a system user.
- `id`: Integer, Primary Key
- `name`: String
- `email`: String (Unique)
- `active`: Boolean
- `password`: Hashed password

### Appointment
Represents a scheduled appointment.
- `id`: Integer, Primary Key
- `created`: DateTime
- `modified`: DateTime
- `title`: String
- `start`: DateTime (Start time)
- `end`: DateTime (End time)
- `allday`: Boolean
- `location`: String
- `description`: Text

## Key Features & Routes

### Authentication
- **Login**: `/login/` (GET, POST)
- **Logout**: `/logout/`

### Appointments
- **Create**: `/appointments/create/` (GET, POST)
- **List**: `/appointments/` (GET) - Lists all appointments ordered by start time.
- **Detail**: `/appointments/<id>/` (GET)
- **Edit**: `/appointments/<id>/edit/` (GET, POST)
- **Delete**: `/appointments/<id>/delete/` (DELETE)

## Setup and Running

1.  **Install Dependencies**:
    ```bash
    pip install Flask Flask-Login Flask-SQLAlchemy WTForms
    ```

2.  **Run the Application**:
    ```bash
    export SECRET_KEY='your-secret-key'
    python manage.py
    ```
    The application will run on `http://127.0.0.1:5000/`.
