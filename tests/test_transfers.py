def test_get_transfers(test_client):

    response = test_client.get("/transfers/")

    assert response.status_code in [200, 401, 403]