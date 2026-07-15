def test_get_warehouses(test_client):

    response = test_client.get("/warehouses/")

    assert response.status_code in [200, 401, 403]