from sqlalchemy.orm import Session
from app.models import Answer, Question
from app.schemas import AnswerCreate
import logging

logger = logging.getLogger(__name__)


def get_answer(db: Session, answer_id: int):
    """Получить ответ по ID"""
    logger.info(f"Fetching answer with ID: {answer_id}")
    return db.query(Answer).filter(Answer.id == answer_id).first()


def create_answer(db: Session, answer: AnswerCreate, question_id: int):
    """Создать ответ на вопрос"""
    logger.info(f"Creating answer for question ID: {question_id}")

    # Проверяем существование вопроса
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        logger.error(f"Question with ID {question_id} not found")
        return None

    db_answer = Answer(
        text=answer.text, user_id=answer.user_id, question_id=question_id
    )
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


def delete_answer(db: Session, answer_id: int):
    """Удалить ответ"""
    logger.info(f"Deleting answer with ID: {answer_id}")
    db_answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if db_answer:
        db.delete(db_answer)
        db.commit()
        return True
    return False


def get_answers_by_question(db: Session, question_id: int):
    """Получить все ответы на вопрос"""
    logger.info(f"Fetching answers for question ID: {question_id}")
    return db.query(Answer).filter(Answer.question_id == question_id).all()
