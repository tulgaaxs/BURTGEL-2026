import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from backend.app import create_app


def make_client():
    return TestClient(create_app("sqlite://"))


def create_product_and_warehouse(client, sku="SKU-01", name="Гурил", warehouse="Төв"):
    product = client.post("/products", json={"sku": sku, "name": name}).json()
    location = client.post("/warehouses", json={"name": warehouse}).json()
    return product, location


def create_document(client, kind, lines):
    response = client.post("/documents", json={"document_type": kind, "lines": lines})
    assert response.status_code == 201, response.text
    return response.json()["id"]


def test_product_create_search_duplicate_and_validation():
    with make_client() as client:
        response = client.post("/products", json={"sku": "SKU-01", "name": "Гурил"})
        assert response.status_code == 201
        assert len(client.get("/products", params={"q": "Гур"}).json()) == 1
        assert client.post("/products", json={"sku": "SKU-01", "name": "Давхардсан"}).status_code == 409
        assert client.post("/products", json={"sku": "", "name": "Нэр"}).status_code == 422
        assert client.get("/products/999").status_code == 404


def test_draft_post_issue_and_duplicate_post_rules():
    with make_client() as client:
        product, warehouse = create_product_and_warehouse(client)
        line = {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "10"}
        receipt_id = create_document(client, "receipt", [line])
        assert client.get("/balances").json() == []
        assert client.post(f"/documents/{receipt_id}/post").status_code == 200
        assert client.post(f"/documents/{receipt_id}/post").status_code == 409

        issue_id = create_document(client, "issue", [{**line, "quantity": "11"}])
        assert client.post(f"/documents/{issue_id}/post").status_code == 409
        assert client.get("/balances").json()[0]["quantity"] == "10.000"

        valid_issue = create_document(client, "issue", [{**line, "quantity": "4"}])
        assert client.post(f"/documents/{valid_issue}/post").status_code == 200
        assert client.get("/balances").json()[0]["quantity"] == "6.000"


def test_same_product_is_separate_per_warehouse():
    with make_client() as client:
        product, first = create_product_and_warehouse(client, warehouse="Агуулах A")
        second = client.post("/warehouses", json={"name": "Агуулах B"}).json()
        receipt = create_document(client, "receipt", [
            {"product_id": product["id"], "warehouse_id": first["id"], "quantity": "8"},
            {"product_id": product["id"], "warehouse_id": second["id"], "quantity": "3"},
        ])
        assert client.post(f"/documents/{receipt}/post").status_code == 200
        rows = client.get("/balances").json()
        quantities = {row["warehouse_name"]: row["quantity"] for row in rows}
        assert quantities == {"Агуулах A": "8.000", "Агуулах B": "3.000"}


def test_duplicate_lines_are_aggregated_before_balance_check():
    with make_client() as client:
        product, warehouse = create_product_and_warehouse(client)
        receipt = create_document(client, "receipt", [
            {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "4"},
            {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "6"},
        ])
        assert client.post(f"/documents/{receipt}/post").status_code == 200
        assert client.get("/balances").json()[0]["quantity"] == "10.000"


def test_multi_line_failure_rolls_back_every_balance_and_movement():
    with make_client() as client:
        flour, warehouse = create_product_and_warehouse(client, "FLOUR", "Гурил")
        tea = client.post("/products", json={"sku": "TEA", "name": "Цай"}).json()
        opening = create_document(client, "receipt", [
            {"product_id": flour["id"], "warehouse_id": warehouse["id"], "quantity": "5"},
            {"product_id": tea["id"], "warehouse_id": warehouse["id"], "quantity": "2"},
        ])
        assert client.post(f"/documents/{opening}/post").status_code == 200

        bad_issue = create_document(client, "issue", [
            {"product_id": flour["id"], "warehouse_id": warehouse["id"], "quantity": "3"},
            {"product_id": tea["id"], "warehouse_id": warehouse["id"], "quantity": "9"},
        ])
        assert client.post(f"/documents/{bad_issue}/post").status_code == 409
        quantities = {row["sku"]: row["quantity"] for row in client.get("/balances").json()}
        assert quantities == {"FLOUR": "5.000", "TEA": "2.000"}

        # Failed posting leaves document in draft; it can be retried after correction is possible.
        assert client.post(f"/documents/{bad_issue}/post").status_code == 409
        assert {row["sku"]: row["quantity"] for row in client.get("/balances").json()} == quantities


def test_posted_document_can_be_reversed_once_and_audited():
    with make_client() as client:
        product, warehouse = create_product_and_warehouse(client)
        receipt = create_document(client, "receipt", [
            {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "7"}
        ])
        assert client.post(f"/documents/{receipt}/post").status_code == 200
        reversed_response = client.post(f"/documents/{receipt}/reverse")
        assert reversed_response.status_code == 200
        assert reversed_response.json()["status"] == "reversed"
        assert client.get("/balances").json()[0]["quantity"] == "0.000"
        assert client.post(f"/documents/{receipt}/reverse").status_code == 409
        assert client.post(f"/documents/{receipt}/post").status_code == 409


def test_reversal_that_would_make_stock_negative_is_atomic():
    with make_client() as client:
        product, warehouse = create_product_and_warehouse(client)
        receipt = create_document(client, "receipt", [
            {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "5"}
        ])
        assert client.post(f"/documents/{receipt}/post").status_code == 200
        issue = create_document(client, "issue", [
            {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "4"}
        ])
        assert client.post(f"/documents/{issue}/post").status_code == 200

        # Reversing the receipt would take the current balance below zero.
        assert client.post(f"/documents/{receipt}/reverse").status_code == 409
        assert client.get("/balances").json()[0]["quantity"] == "1.000"


def test_cancel_only_draft_document():
    with make_client() as client:
        product, warehouse = create_product_and_warehouse(client)
        draft = create_document(client, "receipt", [
            {"product_id": product["id"], "warehouse_id": warehouse["id"], "quantity": "1"}
        ])
        response = client.post(f"/documents/{draft}/cancel")
        assert response.status_code == 200
        assert response.json()["status"] == "cancelled"
        assert client.post(f"/documents/{draft}/post").status_code == 409
        assert client.get("/balances").json() == []
