# Freelancer Platform - Job Submission System

A full-stack web application built for Freelancer.com job submission, featuring a Flask backend with PostgreSQL database and a modern JavaScript frontend.

## Features

- **User Management**: Create and manage freelancer/client profiles
- **Job Posting**: Post jobs with budgets, duration, and required skills
- **Bidding System**: Submit bids on jobs with proposals and estimates
- **Milestone Tracking**: Break projects into payable milestones
- **RESTful API**: Complete API for all operations
- **Docker Support**: Production-ready Docker setup

## Tech Stack

- **Backend**: Flask 2.3.3, Flask-SQLAlchemy, Flask-Migrate
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Frontend**: Vanilla JavaScript with modern CSS
- **Testing**: Pytest with Flask-Testing fixtures
- **Deployment**: Docker & Docker Compose

## Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 15+ (or Docker)
- Docker & Docker Compose (for containerized deployment)

### Local Development

1. Clone the repository
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables:
   ```bash
   export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/job_db
   export SECRET_KEY=your-secret-key
   ```
5. Initialize database:
   ```bash
   flask db init
   flask db migrate
   flask db upgrade
   ```
6. Run the application:
   ```bash
   python run.py
   ```

### Docker Deployment

```bash
docker-compose up --build
```

The application will be available at `http://localhost:5000`

## API Endpoints

### Users
- `GET /api/users` - List all users
- `GET /api/users/<id>` - Get user details
- `POST /api/users` - Create user

### Jobs
- `GET /api/jobs` - List jobs (optional: `?status=open`)
- `GET /api/jobs/<id>` - Get job details
- `POST /api/jobs` - Create job
- `GET /api/jobs/<id>/bids` - List bids for job

### Bids
- `GET /api/bids` - List all bids
- `GET /api/bids/<id>` - Get bid details
- `POST /api/bids` - Create bid
- `POST /api/bids/<id>/accept` - Accept a bid

### Milestones
- `GET /api/milestones` - List all milestones
- `GET /api/milestones/<id>` - Get milestone details
- `POST /api/milestones` - Create milestone
- `POST /api/milestones/<id>/complete` - Mark milestone complete

## Running Tests

```bash
pytest tests/ -v
```

## Project Structure

```
project/
├── app/
│   ├── __init__.py      # App factory
│   ├── config.py        # Configuration
│   ├── models/          # Database models
│   ├── routes/          # API routes
│   └── templates/       # HTML templates
├── docker/
│   └── Dockerfile       # Production Docker image
├── tests/               # Test suite
├── docker-compose.yml    # Docker Compose configuration
├── requirements.txt      # Python dependencies
└── run.py               # Application entry point
```

## License

MIT License
