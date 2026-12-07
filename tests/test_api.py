import sys
from pathlib import Path

# Make the repository root importable when pytest is launched as a console script.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from backend.app import create_app


def make_client():
    app = create_app("sqlite://")
    return TestClient(app)


def test_product_create_list_search_and_duplicate():
    with make_client() as client:
        response = client.post("/products", json={"sku": "SKU-01", "name": "Гурил"})
        assert response.status_code == 201
        assert response.json()["sku"] == "SKU-01"

        assert client.get("/products").status_code == 200
        assert len(client.get("/products", params={"q": "Гур"}).json()) == 1
        assert client.post("/products", json={"sku": "SKU-01", "name": "Давхардсан"}).status_code == 409
        assert client.post("/products", json={"sku": "", "name": "Нэр"}).status_code == 422


def test_get_missing_product_returns_404():
    with make_client() as client:
        assert client.get("/products/999").status_code == 404


def test_posted_receipt_and_issue_prevent_negative_balance():
    with make_client() as client:
        product = client.post("/products", json={"sku": "SKU-02", "name": "Цай"}).json()
        warehouse = client.post("/warehouses", json={"name": "Төв агуулах"}).json()

        receipt = client.post("/documents", json={
            "document_type": "receipt",
            "lines": [{"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "10"}],
        })
        assert receipt.status_code == 201
        document_id = receipt.json()["id"]
        # Draft баримт үлдэгдэлд хараахан нөлөөлөхгүй.
        assert client.get("/balances").json() == []
        assert client.post(f"/documents/{document_id}/post").status_code == 200
        assert client.post(f"/documents/{document_id}/post").status_code == 409

        issue = client.post("/documents", json={
            "document_type": "issue",
            "lines": [{"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "11"}],
        }).json()
        assert client.post(f"/documents/{issue['id']}/post").status_code == 409
        assert client.get("/balances").json()[0]["quantity"] == "10.000"

        negative = client.post("/documents", json={
            "document_type": "issue",
            "lines": [{"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "-1"}],
        })
        assert negative.status_code == 422

        valid_issue = client.post("/documents", json={
            "document_type": "issue",
            "lines": [{"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "4"}],
        }).json()
        assert client.post(f"/documents/{valid_issue['id']}/post").status_code == 200
        assert client.get("/balances").json()[0]["quantity"] == "6.000"
