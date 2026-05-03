# backend/routes/auth_routes.py
from fastapi import APIRouter, HTTPException
from models import UserRegister, UserLogin, TokenResponse
from database import get_connection
from auth import hash_password, verify_password, create_access_token
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/register", status_code=201)
def register(user: UserRegister):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if username already exists
    existing = cursor.execute(
        "SELECT id FROM users WHERE username = ?", (user.username,)
    ).fetchone()

    if existing:
        conn.close()
        logger.warning(f"Registration failed: username '{user.username}' already taken")
        raise HTTPException(status_code=400, detail="Username already taken")

    hashed = hash_password(user.password)
    cursor.execute(
        "INSERT INTO users (username, hashed_password) VALUES (?, ?)",
        (user.username, hashed)
    )
    conn.commit()
    conn.close()

    logger.info(f"New user registered: {user.username}")
    return {"message": "User registered successfully"}

@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin):
    conn = get_connection()
    cursor = conn.cursor()

    row = cursor.execute(
        "SELECT id, hashed_password FROM users WHERE username = ?", (user.username,)
    ).fetchone()
    conn.close()

    if not row or not verify_password(user.password, row["hashed_password"]):
        logger.warning(f"Failed login attempt for username: {user.username}")
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user.username, "user_id": row["id"]})
    logger.info(f"User logged in: {user.username}")
    return {"access_token": token, "token_type": "bearer"}
