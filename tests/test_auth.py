def test_register(test_client):

    response = test_client.post(
        "/auth/register",
        json={
            "username": "admin",
            "email": "admin@gmail.com",
            "password": "Admin123",
            "role": "Admin"
        }
    )

    assert response.status_code == 200


def test_login(test_client):

    response = test_client.post(
        "/auth/login",
        json={
            "email": "admin@gmail.com",
            "password": "Admin123"
        }
    )

    assert response.status_code == 200

    assert "access_token" in response.json()