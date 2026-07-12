"""
Register API Tests
"""


def test_register_success(
    client,
    test_user,
):

    response = client.post(
        "/api/v1/auth/register",
        json=test_user,
    )


    assert response.status_code in [
        200,
        201,
    ]


def test_register_missing_email(
    client,
):

    response = client.post(
        "/api/v1/auth/register",
        json={
            "password": "Password@123"
        },
    )


    assert response.status_code == 422