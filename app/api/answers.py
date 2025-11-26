from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import AnswerCreate, AnswerResponse
from app.crud import answer as answer_crud

router = APIRouter()


@router.post(
    "/questions/{question_id}/answers/",
    response_model=AnswerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_answer(
    question_id: int, answer: AnswerCreate, db: Session = Depends(get_db)
):
    """Добавить ответ к вопросу"""
    if not answer.text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Answer text cannot be empty",
        )

    if not answer.user_id.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="User ID cannot be empty"
        )

    db_answer = answer_crud.create_answer(db=db, answer=answer, question_id=question_id)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Question not found"
        )
    return db_answer


@router.get("/{answer_id}", response_model=AnswerResponse)
def read_answer(answer_id: int, db: Session = Depends(get_db)):
    """Получить конкретный ответ"""
    db_answer = answer_crud.get_answer(db, answer_id=answer_id)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Answer not found"
        )
    return db_answer


@router.delete("/{answer_id}")
def delete_answer(answer_id: int, db: Session = Depends(get_db)):
    """Удалить ответ"""
    success = answer_crud.delete_answer(db, answer_id=answer_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Answer not found"
        )
    return {"message": "Answer deleted successfully"}
