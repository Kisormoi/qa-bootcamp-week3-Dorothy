import pytest
import requests
import sqlite3
from pathlib import Path

Base_Url = "https://api.practicesoftwaretesting.com"

@pytest.fixture
def cart():
    # SETUP: create a new cart
    r = requests.post(f"{Base_Url}/carts", timeout=10)

    assert r.status_code == 201, r.text

    cart_id = r.json()["id"]

    print(f"Created cart id: {cart_id}")

    #Give the cart id to be used in test
    yield cart_id

    #TEARDOWN: delete the cart after completing the test
    r = requests.delete(f"{Base_Url}/carts/{cart_id}", timeout=10)
    assert r.status_code == 204, r.text

    print(f"Deleted cart id: {cart_id}")

@pytest.fixture
def product_id():
    r = requests.get(f"{Base_Url}/products", timeout=10)

    assert r.status_code == 200, r.text

    first_product = r.json()["data"][0]

    assert first_product.get("id") is not None

    return first_product["id"]

@pytest.fixture
def product_ids():
    r = requests.get(f"{Base_Url}/products", timeout=10)

    assert r.status_code == 200, r.text

    products = r.json()["data"][:3]

    assert len(products) == 3

    ids =[product["id"] for product in products]

    assert all(ids)

    return ids

@pytest.fixture
def db():
    # Setup: create a connection to the SQLite database
    db_path = Path(__file__).parent.parent / "data" / "shop.db"
    connection = sqlite3.connect(db_path)
    yield connection
    # Teardown: close the database connection
    connection.close()