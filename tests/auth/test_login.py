"""
Login API Tests
"""


def test_login_success(
    client,
    login_payload,
):

    response = client.post(
        "/api/v1/auth/login",
        json=login_payload,
    )


    assert response.status_code == 200


def test_login_invalid_password(
    client,
):

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "sagar@test.com",
            "password": "wrongpassword"
        },
    )


    assert response.status_code in [
        400,
        401,
    ]