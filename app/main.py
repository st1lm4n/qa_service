from fastapi import FastAPI
from contextlib import asynccontextmanager
import logging
import time
from app.database import engine, Base
from app.api import questions_router, answers_router

# Настройка логирования
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def create_tables_with_retry(max_retries=5, delay=2):
    """Создание таблиц с повторными попытками"""
    for attempt in range(max_retries):
        try:
            Base.metadata.create_all(bind=engine)
            logger.info("✅ Database tables created successfully")
            return True
        except Exception as e:
            logger.warning(
                f"⚠️ Attempt {attempt + 1}/{max_retries}: Failed to create tables: {e}"
            )
            if attempt < max_retries - 1:
                time.sleep(delay)
            else:
                logger.error("❌ Failed to create database tables after all retries")
                raise


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ждем пока база данных станет доступной и создаем таблицы
    create_tables_with_retry()
    yield
    # Очистка при завершении
    logger.info("🔴 Application shutdown")


app = FastAPI(
    title="QA Service API",
    description="API сервис для вопросов и ответов",
    version="1.0.0",
    lifespan=lifespan,
)

# Подключаем роутеры
app.include_router(questions_router, prefix="/questions", tags=["Questions"])
app.include_router(answers_router, prefix="/answers", tags=["Answers"])


@app.get("/")
async def root():
    return {
        "message": "QA Service API is running",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
async def health_check():
    try:
        # Проверяем подключение к базе данных
        with engine.connect() as conn:
            conn.execute("SELECT 1")
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}
