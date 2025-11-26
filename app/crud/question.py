from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Question, Answer
from app.schemas import QuestionCreate
import logging

logger = logging.getLogger(__name__)


def get_questions(db: Session, skip: int = 0, limit: int = 100):
    """Получить список вопросов с количеством ответов"""
    logger.info("Fetching questions list")
    questions = db.query(Question).offset(skip).limit(limit).all()

    # Добавляем количество ответов для каждого вопроса
    for question in questions:
        question.answers_count = (
            db.query(func.count(Answer.id))
            .filter(Answer.question_id == question.id)
            .scalar()
        )

    return questions


def get_question(db: Session, question_id: int):
    """Получить вопрос по ID"""
    logger.info(f"Fetching question with ID: {question_id}")
    return db.query(Question).filter(Question.id == question_id).first()


def create_question(db: Session, question: QuestionCreate):
    """Создать новый вопрос"""
    logger.info("Creating new question")
    db_question = Question(text=question.text)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question


def delete_question(db: Session, question_id: int):
    """Удалить вопрос (каскадно удалит ответы)"""
    logger.info(f"Deleting question with ID: {question_id}")
    db_question = db.query(Question).filter(Question.id == question_id).first()
    if db_question:
        db.delete(db_question)
        db.commit()
        return True
    return False
