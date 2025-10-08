# Life Ink (TaTTTy) API - FastAPI Backend

AI-Powered Tattoo Design Generator Backend API built with FastAPI and PostgreSQL (Neon).

## Features

- ✅ FastAPI backend with automatic API documentation
- ✅ PostgreSQL database connection (Neon compatible)
- ✅ User authentication with JWT tokens
- ✅ SQLAlchemy ORM with comprehensive models
- ✅ Pydantic schemas for validation
- ✅ CORS middleware configured
- ✅ Health check endpoint
- ✅ Comprehensive database schema (users, artists, designs, bookings, products, etc.)

## Project Structure

```
tatz2/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication utilities
│   └── routers/
│       ├── __init__.py
│       ├── auth.py          # Authentication endpoints
│       └── users.py         # User endpoints
├── db/
│   └── init_sql             # Database schema SQL
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your Neon PostgreSQL connection string:

```env
# Get this from your Neon dashboard
DATABASE_URL=postgresql://user:password@ep-xxx.us-east-2.aws.neon.tech/lifeink?sslmode=require

# Generate a secure secret key (you can use: openssl rand -hex 32)
SECRET_KEY=your-secret-key-here-change-this-in-production

# Application settings
APP_NAME=Life Ink API
DEBUG=True
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

### 3. Initialize Database

Before running the application, execute the database schema:

1. Go to your Neon console
2. Open the SQL Editor
3. Copy and paste the contents of `db/init_sql`
4. Execute the SQL to create all tables, indexes, triggers, and functions

### 4. Run the Application

Start the development server:

```bash
# Method 1: Using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Method 2: Using Python
python -m app.main
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Public Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check (tests database connection)
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### Protected Endpoints (Requires Authentication)

- `GET /auth/me` - Get current user profile
- `GET /users/` - List all active users
- `GET /users/{user_id}` - Get specific user
- `PUT /users/me` - Update current user profile

## Authentication

The API uses JWT (JSON Web Tokens) for authentication.

### Register a New User

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Doe",
    "password": "securepassword123"
  }'
```

### Login

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=user@example.com&password=securepassword123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Using the Token

Include the token in the Authorization header:

```bash
curl -X GET http://localhost:8000/auth/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Database Models

The application includes comprehensive models for:

- **Users** - User accounts with authentication
- **Artists** - Artist profiles with specialties and ratings
- **Portfolio Items** - Artist portfolio images
- **Designs** - AI-generated tattoo designs
- **Booking Requests** - Appointment bookings
- **Conversations** - Chat between users and artists
- **Products** - E-commerce products
- **Orders** - Order management
- **Blog Posts** - Content management
- **Reviews** - Artist reviews and ratings
- **Notifications** - User notifications

## Development

### Auto-reload

The server automatically reloads when you make changes to the code (when running with `--reload` flag).

### API Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Database Migrations

For production, use Alembic for database migrations:

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create a migration
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head
```

## Testing

Test the health endpoint:

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2025-01-07T17:15:00.000000"
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `SECRET_KEY` | JWT secret key | Required |
| `APP_NAME` | Application name | Life Ink API |
| `DEBUG` | Debug mode | False |
| `ALLOWED_ORIGINS` | CORS allowed origins | localhost:3000 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration | 30 |

## Security

- Passwords are hashed using bcrypt
- JWT tokens for stateless authentication
- CORS configured for frontend integration
- Row Level Security (RLS) policies in database
- Input validation with Pydantic

## Next Steps

1. Add more API endpoints (artists, designs, bookings, etc.)
2. Implement file upload for images
3. Add AI integration for tattoo design generation
4. Implement real-time chat with WebSockets
5. Add email verification
6. Implement payment processing (Stripe)
7. Add search and filtering
8. Implement caching (Redis)

## License

Proprietary - Life Ink (TaTTTy)
