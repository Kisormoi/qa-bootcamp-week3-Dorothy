import requests

Base_url = "https://api.practicesoftwaretesting.com"

def test_get_products_returns_200_and_total():
    r = requests.get(f"{Base_url}/products", timeout=10)

    assert r.status_code == 200, r.text

    data = r.json()

    print(f"Total products: {data['total']}")

    assert isinstance(data["total"], int)
    assert data["total"] > 0

   
def test_first_product_has_name_and_price():
    r = requests.get(f"{Base_url}/products", timeout=10)

    assert r.status_code == 200, r.text
    first_product = r.json()["data"][0]

    assert first_product.get("name")
    assert first_product.get("price") is not None