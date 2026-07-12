"""
Pytest Configuration

Shared fixtures for all tests.
"""

import pytest

from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():

    """
    FastAPI Test Client
    """

    return TestClient(app)


@pytest.fixture
def test_user():

    """
    Dummy user data.
    """

    return {
        "first_name": "Sagar",
        "last_name": "Rathod",
        "email": "sagar@test.com",
        "password": "Password@123"
    }


@pytest.fixture
def login_payload():

    return {
        "email": "sagar@test.com",
        "password": "Password@123"
    }


@pytest.fixture
def token():

    return "dummy_access_token"