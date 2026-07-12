"""
Forgot Password Tests
"""


def test_forgot_password_success(
    client,
):

    response = client.post(
        "/api/v1/auth/forgot-password",
        json={
            "email":
            "sagar@test.com"
        },
    )


    assert response.status_code == 200


def test_forgot_password_invalid_email(
    client,
):

    response = client.post(
        "/api/v1/auth/forgot-password",
        json={
            "email":
            "invalid"
        },
    )


    assert response.status_code == 422