
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_home_page():

    response = client.get("/")

    assert response.status_code == 200
    assert "FastAPI Streaming Endpoint" in response.text
    assert "Start streaming" in response.text


def test_stream_endpoint_returns_sse_and_done():

    response = client.post("/chat/stream")

    assert response.status_code == 200

    assert response.headers[
        "content-type"
    ].startswith("text/event-stream")

    assert "data: [DONE]\n\n" in response.text

    assert '"Hello! "' in response.text

    assert '"FastAPI "' in response.text
