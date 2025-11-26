import pytest


def test_create_question(client):
    """Тест создания вопроса"""
    response = client.post("/questions/", json={"text": "What is FastAPI?"})
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "What is FastAPI?"
    assert "id" in data


def test_get_questions(client):
    """Тест получения списка вопросов"""
    # Сначала создаем вопрос
    client.post("/questions/", json={"text": "Test question"})

    response = client.get("/questions/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0


def test_get_question_not_found(client):
    """Тест получения несуществующего вопроса"""
    response = client.get("/questions/999")
    assert response.status_code == 404


def test_create_empty_question(client):
    """Тест создания вопроса с пустым текстом"""
    response = client.post("/questions/", json={"text": ""})
    assert response.status_code == 400
