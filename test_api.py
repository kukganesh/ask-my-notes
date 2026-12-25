from fastapi.testclient import TestClient
from api import app

client = TestClient(app)


def fake_answer(question, expectation=""):
    return {"answer": "hello", "sources": ["day1_notes.md"]}


def test_empty_question():
    response = client.post("/ask", json={"question": ""})
    assert response.status_code == 422


def test_valid_question(monkeypatch):
    monkeypatch.setattr("api.answer_question", fake_answer)
    response = client.post("/ask", json={"question": "what is a stack?"})
    assert response.status_code == 200


def test_response_shape(monkeypatch):
    monkeypatch.setattr("api.answer_question", fake_answer)
    data = client.post("/ask", json={"question": "what is a stack?"}).json()
    assert isinstance(data["answer"], str)
    assert isinstance(data["sources"], list)