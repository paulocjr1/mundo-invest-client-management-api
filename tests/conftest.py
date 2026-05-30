import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import Base, engine

from app.models.cliente import Cliente
from app.models.webhook_event import WebhookEvent


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)