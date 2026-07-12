"""
Logout API Tests
"""


def test_logout_success(
    client,
    token,
):

    response = client.post(
        "/api/v1/auth/logout",
        headers={
            "Authorization":
            f"Bearer {token}"
        },
    )


    assert response.status_code == 200