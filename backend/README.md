# Urban Intelligence Platform - Backend

Production-ready backend for AI-powered Urban Intelligence Platform.

## Tech Stack

- **FastAPI** - Modern Python web framework
- **PostgreSQL** - Primary database
- **Tortoise ORM** - Async ORM
- **Pydantic** - Data validation
- **JWT** - Authentication
- **Scikit-learn** - Machine learning

## Features

✅ JWT-based authentication  
✅ Role-based access control (ADMIN/CITIZEN)  
✅ Modular architecture  
✅ Comprehensive error handling  
✅ Audit logging  
✅ Production-ready configuration  

## Setup

### Prerequisites

- Python 3.10+
- PostgreSQL 14+

### Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Setup database:
```bash
# Create PostgreSQL database
createdb urban_intelligence

# Or using psql
psql -U postgres -c "CREATE DATABASE urban_intelligence;"
```

5. Run migrations:
```bash
# Database schema will be auto-created on first run
```

### Running the Application

Development mode:
```bash
python -m app.main
```

Or with uvicorn directly:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### API Documentation

Once running, access:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
backend/
├── app/
│   ├── main.py              # Application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models/              # Database models
│   │   ├── user.py
│   │   ├── environment_data.py
│   │   ├── traffic_data.py
│   │   ├── service_data.py
│   │   ├── analytics_result.py
│   │   ├── scenario_result.py
│   │   ├── alert.py
│   │   └── audit_log.py
│   ├── schemas/             # Pydantic schemas
│   │   └── auth.py
│   ├── api/                 # API endpoints
│   │   └── auth.py
│   ├── services/            # Business logic
│   │   └── auth_service.py
│   └── utils/               # Utilities
│       ├── logger.py
│       ├── exceptions.py
│       └── helpers.py
├── requirements.txt
├── .env.example
└── README.md
```

## Authentication

### Register User
```bash
POST /api/v1/auth/register
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePass123",
  "role": "CITIZEN"
}
```

### Login
```bash
POST /api/v1/auth/login
{
  "email": "john@example.com",
  "password": "SecurePass123"
}
```

### Get Current User
```bash
GET /api/v1/auth/me
Authorization: Bearer <token>
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | postgres://user:password@localhost:5432/urban_intelligence |
| SECRET_KEY | JWT secret key | (required) |
| ALGORITHM | JWT algorithm | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Token expiration | 1440 (24h) |
| ENVIRONMENT | Environment mode | development |

## License

MIT
