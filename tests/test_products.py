def test_get_products(test_client):

    response = test_client.get("/products/")

    assert response.status_code in [200, 401, 403]