"""
Refresh Token Tests
"""


def test_refresh_token_success(
    client,
):

    response = client.post(
        "/api/v1/auth/refresh-token",
        json={
            "refresh_token":
            "dummy_refresh_token"
        },
    )


    assert response.status_code == 200


def test_refresh_token_invalid(
    client,
):

    response = client.post(
        "/api/v1/auth/refresh-token",
        json={
            "refresh_token":
            "invalid"
        },
    )


    assert response.status_code in [
        400,
        401,
    ]