def test_inventory_report(test_client):

    response = test_client.get("/reports/inventory")

    assert response.status_code in [200, 401, 403]