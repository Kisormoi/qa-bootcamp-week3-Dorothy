import requests

Base_Url = "https://api.practicesoftwaretesting.com"

def test_get_products_returns_200_and_total():
    r = requests.get(f"{Base_Url}/products", timeout=10)

    assert r.status_code == 200, r.text

    data = r.json()

    print(f"Total products: {data['total']}")

    assert isinstance(data["total"], int)
    assert data["total"] > 0
   