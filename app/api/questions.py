from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas import QuestionCreate, QuestionResponse, QuestionListResponse
from app.crud import question as question_crud

router = APIRouter()


@router.get("/", response_model=List[QuestionListResponse])
def read_questions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список всех вопросов"""
    questions = question_crud.get_questions(db, skip=skip, limit=limit)
    return questions


@router.post("/", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
def create_question(question: QuestionCreate, db: Session = Depends(get_db)):
    """Создать новый вопрос"""
    if not question.text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question text cannot be empty",
        )

    return question_crud.create_question(db=db, question=question)


@router.get("/{question_id}", response_model=QuestionResponse)
def read_question(question_id: int, db: Session = Depends(get_db)):
    """Получить вопрос и все ответы на него"""
    db_question = question_crud.get_question(db, question_id=question_id)
    if db_question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Question not found"
        )
    return db_question


@router.delete("/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    """Удалить вопрос (вместе с ответами)"""
    success = question_crud.delete_question(db, question_id=question_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Question not found"
        )
    return {"message": "Question deleted successfully"}
