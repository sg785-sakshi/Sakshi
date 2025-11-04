import pytest


@pytest.fixture(scope="session")
def fastAPItestClient():
    from api import user
    from main import app
    from fastapi.testclient import TestClient

    test_client = TestClient(app)
    app.include_router(user.router)
    return test_client
