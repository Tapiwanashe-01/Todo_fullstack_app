
# Full-Stack To-Do Application

A complete full-stack todo application with user authentication, built with FastAPI (Python) backend and React + TypeScript frontend.

## 🚀 Features

### Backend
- User registration with secure password hashing (bcrypt)
- JWT-based authentication
- Protected routes with token validation
- Request/response logging
- CORS enabled for frontend integration
- SQLite database for data persistence

### Frontend
- User registration and login pages
- Protected dashboard for authenticated users
- Todo CRUD operations (Create, Read, Update, Delete)
- Loading states and error handling
- Responsive design with Tailwind CSS
- TypeScript for type safety

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

## 🛠️ Installation

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python -c "from database import init_db; init_db()"
uvicorn main:app --reload --host 127.0.0.1 --port 8000