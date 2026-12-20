import pytest
from fastapi.testclient import TestClient

from api.api_main import app

client = TestClient(app)


def test_ping_success() -> None:
    """Проверяет успешный ответ API на запрос ping."""
    response = client.get("/ping")

    assert response.status_code == 200
    assert response.json() == {"message": "pong"}


def test_process_success(monkeypatch: pytest.MonkeyPatch) -> None:
    """Проверяет успешную обработку изображения через API."""

    class FakeResult:
        def __init__(self) -> None:
            self.blocks = [{"text": "Привет", "confidence": 0.95}]

    def fake_process(image_path: str) -> FakeResult:
        return FakeResult()

    monkeypatch.setattr(
        "api.api_main.processor.process",
        fake_process,
    )

    response = client.post(
        "/process",
        params={"image_path": "test.png"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "test.png: найдено блоков 1"
    assert len(data["result"]) == 1
    assert data["result"][0]["text"] == "Привет"


def test_process_file_not_found(monkeypatch: pytest.MonkeyPatch) -> None:
    """API возвращает 404, если файла нет."""

    def fake_process(image_path: str) -> None:
        raise FileNotFoundError("Изображения не существует")

    monkeypatch.setattr("api.api_main.processor.process", fake_process)

    response = client.post("/process", params={"image_path": "fake.png"})

    assert response.status_code == 404
    detail = response.json()["detail"]
    assert "Файл не найден" in detail["message"]


def test_process_processing_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """API возвращает 422, если не удалось обработать."""

    def fake_process(image_path: str) -> None:
        raise Exception("Некорректный файл")

    monkeypatch.setattr("api.api_main.processor.process", fake_process)

    response = client.post("/process", params={"image_path": "fake.txt"})

    assert response.status_code == 422
    detail = response.json()["detail"]
    assert "Не удалось обработать" in detail["message"]
