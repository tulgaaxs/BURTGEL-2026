import os
from pathlib import Path

# Test database тусдаа файл; хэрэглэгчийн бодит database-д хүрэхгүй.
TEST_DB = Path(__file__).with_name("test_warehouse.db")
os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB.as_posix()}"

from fastapi.testclient import TestClient  # noqa: E402
from backend.app.database import Base, engine  # noqa: E402
from backend.app.main import app  # noqa: E402

client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def teardown_module():
    Base.metadata.drop_all(bind=engine)
    if TEST_DB.exists():
        TEST_DB.unlink()


def test_get_products_returns_empty_list():
    response = client.get("/products")
    assert response.status_code == 200
    assert response.json() == []


def test_post_then_get_product():
    created = client.post("/products", json={"sku": "SKU-001", "name": "Keyboard"})
    assert created.status_code == 201
    assert created.json()["sku"] == "SKU-001"

    listed = client.get("/products")
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_duplicate_sku_returns_409():
    payload = {"sku": "SKU-002", "name": "Mouse"}
    assert client.post("/products", json=payload).status_code == 201
    duplicate = client.post("/products", json=payload)
    assert duplicate.status_code == 409
    assert duplicate.json()["detail"]["code"] == "DUPLICATE_SKU"


def test_invalid_product_returns_422():
    response = client.post("/products", json={"sku": " ", "name": ""})
    assert response.status_code == 422
