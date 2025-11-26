import pytest


def test_create_answer(client):
    """Тест создания ответа"""
    # Сначала создаем вопрос
    question_response = client.post("/questions/", json={"text": "Test question"})
    question_id = question_response.json()["id"]

    # Создаем ответ
    response = client.post(
        f"/answers/questions/{question_id}/answers/",
        json={"text": "Test answer", "user_id": "user123"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "Test answer"
    assert data["user_id"] == "user123"


def test_create_answer_invalid_question(client):
    """Тест создания ответа для несуществующего вопроса"""
    response = client.post(
        "/answers/questions/999/answers/",
        json={"text": "Test answer", "user_id": "user123"},
    )
    assert response.status_code == 404


def test_get_answer(client):
    """Тест получения ответа"""
    # Создаем вопрос и ответ
    question_response = client.post("/questions/", json={"text": "Test question"})
    question_id = question_response.json()["id"]

    answer_response = client.post(
        f"/answers/questions/{question_id}/answers/",
        json={"text": "Test answer", "user_id": "user123"},
    )
    answer_id = answer_response.json()["id"]

    # Получаем ответ
    response = client.get(f"/answers/{answer_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "Test answer"
