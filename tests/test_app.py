"""Проверки HTTP-ответов и независимости экземпляров приложения."""

# pytest запускает тесты и подготавливает необходимые для них объекты.
import pytest

from app import create_app


# Перед каждым тестом, использующим client, создаём новое приложение.
@pytest.fixture
def client():
    application = create_app()

    # Включаем режим тестирования Flask.
    application.config.update(TESTING=True)

    # Клиент отправляет запросы внутри Python, без отдельного сервера.
    return application.test_client()


# assert проверяет условие: если оно ложно, тест завершается с ошибкой.
def test_health_status(client):
    # GET /health должен вернуть код 200 — успешный ответ.
    assert client.get("/health").status_code == 200


def test_health_body(client):
    # Проверяем содержимое JSON-ответа.
    assert client.get("/health").get_json() == {"status": "ok"}


def test_health_content_type(client):
    # Проверяем, что ответ имеет формат JSON.
    assert client.get("/health").mimetype == "application/json"


def test_unknown_route(client):
    # Несуществующий адрес должен вернуть 404 — не найдено.
    assert client.get("/missing").status_code == 404


def test_post_not_allowed(client):
    # POST для /health не разрешён: ожидаем код 405.
    assert client.post("/health").status_code == 405


def test_head_health(client):
    # HEAD запрашивает ответ без его тела.
    response = client.head("/health")

    # Запрос успешен, но содержимое ответа пустое.
    assert response.status_code == 200
    assert response.data == b""


def test_independent_instances():
    # Создаём два отдельных экземпляра приложения.
    first, second = create_app(), create_app()

    # Добавляем настройку только в первый экземпляр.
    first.config["LAB_MARKER"] = True

    # Во втором её быть не должно: экземпляры независимы.
    assert "LAB_MARKER" not in second.config
