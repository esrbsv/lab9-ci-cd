"""HTTP contract and factory isolation tests."""

import pytest

from app import create_app


@pytest.fixture
def client():
    application = create_app()
    application.config.update(TESTING=True)
    return application.test_client()


def test_health_status(client):
    assert client.get("/health").status_code == 200


def test_health_body(client):
    assert client.get("/health").get_json() == {"status": "ok"}


def test_health_content_type(client):
    assert client.get("/health").mimetype == "application/json"


def test_unknown_route(client):
    assert client.get("/missing").status_code == 404


def test_post_not_allowed(client):
    assert client.post("/health").status_code == 405


def test_head_health(client):
    response = client.head("/health")
    assert response.status_code == 200
    assert response.data == b""


def test_independent_instances():
    first, second = create_app(), create_app()
    first.config["LAB_MARKER"] = True
    assert "LAB_MARKER" not in second.config
