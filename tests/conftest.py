# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import pytest
from fastapi.testclient import TestClient
from trading_calendar.main import app

client = TestClient(app)

@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client
