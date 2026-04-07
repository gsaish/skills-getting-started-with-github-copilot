import copy
import pytest
from fastapi.testclient import TestClient

from src.app import app, activities

# Store initial state
_initial_activities = copy.deepcopy(activities)

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture(autouse=True)
def reset_activities():
    global activities
    activities = copy.deepcopy(_initial_activities)