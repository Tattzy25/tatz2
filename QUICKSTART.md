# Quick Start Guide

Get your Life Ink API up and running in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Neon PostgreSQL account (free tier available at [neon.tech](https://neon.tech))

## Step-by-Step Setup

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup Neon Database

1. Go to [console.neon.tech](https://console.neon.tech)
2. Create a new project (or use existing)
3. Copy your connection string from the dashboard
4. Open SQL Editor in Neon console
5. Copy all contents from `db/init_sql` file
6. Paste and execute in SQL Editor to create all tables

### 3. Configure Environment

Edit the `.env` file and replace with your actual Neon connection string:

```env
DATABASE_URL=postgresql://YOUR_USER:YOUR_PASSWORD@YOUR_HOST.neon.tech/YOUR_DB?sslmode=require
```

**Important:** Make sure to use your actual connection string from Neon dashboard!

### 4. Start the Server

```bash
python run.py
```

Or using uvicorn directly:

```bash
uvicorn app.main:app --reload
```

### 5. Test the API

Open your browser and visit:
- http://localhost:8000 - Root endpoint
- http://localhost:8000/docs - Interactive API documentation
- http://localhost:8000/health - Check database connection

## Quick API Test

### Register a User

```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "name": "Test User",
    "password": "testpass123"
  }'
```

### Login

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=testpass123"
```

### Get Your Profile

```bash
# Replace YOUR_TOKEN with the token from login response
curl -X GET http://localhost:8000/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## Troubleshooting

### Import Errors in VSCode

The Pylance errors you see are normal before installing dependencies. Install packages to resolve:
```bash
pip install -r requirements.txt
```

### Database Connection Failed

1. Verify your DATABASE_URL in `.env` is correct
2. Check your Neon project is active
3. Ensure you executed the `db/init_sql` script in Neon console
4. Test with: `curl http://localhost:8000/health`

### Port Already in Use

If port 8000 is busy, use a different port:
```bash
uvicorn app.main:app --reload --port 8001
```

## Next Steps

- Explore the API docs at http://localhost:8000/docs
- Read the full README.md for detailed information
- Start building your frontend application
- Add more endpoints in `app/routers/`

## Need Help?

Check the README.md for comprehensive documentation and examples.
