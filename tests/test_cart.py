import requests

Base_Url = "https://api.practicesoftwaretesting.com"  
    
def test_adding_product_to_cart(cart, product_id):
    
    # add product to cart
    add_response = requests.post(f"{Base_Url}/carts/{cart}", json={"product_id": product_id, "quantity": 1}, timeout=10)

    assert add_response.status_code == 200, add_response.text

    # retrieve the cart
    get_response = requests.get(f"{Base_Url}/carts/{cart}", timeout=10)
    assert get_response.status_code == 200, get_response.text

    cart_data = get_response.json()
    print(f"Cart data: {cart_data}")

    #confirm product is in cart
    assert product_id in str(cart_data)

def test_missing_quantity_rejected(cart, product_id):

    # Set Accept header
    headers = {
        "Accept": "application/json"
    }
    # add product to cart without quantity
    add_response = requests.post(f"{Base_Url}/carts/{cart}", json={"product_id": product_id}, headers=headers, timeout=10)
    assert add_response.status_code == 422, add_response.text

     # Confirm the error message mentions quantity
    print(f"Error message: {add_response.text}")
    assert "quantity" in add_response.text.lower()
