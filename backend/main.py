# backend/main.py
import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from routes.auth_routes import router as auth_router
from routes.todo_routes import router as todo_router

# ── Logging setup ──────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ── App init ───────────────────────────────────────────────
app = FastAPI(title="Todo API", version="1.0.0")

# ── CORS - Updated for React Vite ─────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# ── Request logging middleware ─────────────────────────────
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Incoming: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response: {response.status_code}")
    return response

# ── DB Init ────────────────────────────────────────────────
@app.on_event("startup")
def startup():
    init_db()
    logger.info("Database initialized")

# ── Routes ────────────────────────────────────────────────
app.include_router(auth_router, tags=["Auth"])
app.include_router(todo_router, tags=["Todos"])

@app.get("/")
def root():
    return {"status": "API is running"}

@app.options("/{rest_of_path:path}")
async def options_handler():
    return {"message": "OK"}
