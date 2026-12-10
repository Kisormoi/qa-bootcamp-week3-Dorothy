import requests
import pytest

Base_Url = "https://api.practicesoftwaretesting.com"
# TEST CASE1
#
# 1. Test adding 3 different products to the cart.
#    Expected Result: All 3 products should be added successfully,
#    and the cart should contain all 3 products.

@pytest.mark.parametrize(
    "product_index",
    [0, 1, 2],
    ids=["first_product", "second_product", "third_product"]
)

def test_add_multiple_products_to_cart(cart, product_id, product_index):

   # Add one product to the cart
    add_response = requests.post(
        f"{Base_Url}/carts/{cart}",
        json={"product_id": product_id, "quantity": 1},
        timeout=10
    )

    assert add_response.status_code == 200, add_response.text

   #Retrieving the cart
    get_response = requests.get(f"{Base_Url}/carts/{cart}", timeout=10)

    assert get_response.status_code == 200, get_response.text

    cart_data = get_response.json()
    print(f"cart data: {cart_data}")

   #check all 3 products are in the cart 
    cart_product_ids = [
        item["product_id"] for item in cart_data["cart_items"]
     ]

    assert product_id in cart_product_ids

#TEST CASE 2
#
# 2. Test adding a non-existent product to the cart.
#    Expected Result: The API should return status code 422,
#    with an error message indicating that the product ID is invalid.
def test_add_non_existent_product(cart):
   
   #Set accept header
   headers = {"accept": "application/json"}

   #add product to cart with invalid product id
   add_response = requests.post(
    f"{Base_Url}/carts/{cart}",
    json={"product_id": "nonexistent123", "quantity": 1},
    headers=headers,
    timeout=10
)

   assert add_response.status_code == 422

    # Confirm the error message mentions product id is invalid
   print(f"Error message: {add_response.text}")
   assert "product id is invalid" in add_response.text.lower()

   
   