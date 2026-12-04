import pytest

@pytest.mark.xfail(
      strict=True,
      reason= "Known database defect: 3 orders referenced customer ids that do not exist. Found using LEFT JOIN"
)
def test_every_order_has_a_customer(db):
   query = """
        SELECT O.id, O.customer_id 
        FROM orders O 
        LEFT JOIN customers C ON O.customer_id = C.id 
        WHERE C.id IS NULL;
    """

   cursor = db.cursor()
   cursor.execute(query)
   violations = cursor.fetchall()

   assert len(violations) == 0, (f"Found {len(violations)} orders without an existing customer: "f"{violations}")

@pytest.mark.xfail(
      strict=True,
      reason= "Known database defect: 4 customer records contained duplicated 2 email addresses. Found using GROUP BY"
)
def test_no_two_customers_share_an_email_address(db):
   query = """
        SELECT name, email
        FROM customers
        WHERE email IN (
        SELECT email
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1);
    """

   cursor = db.cursor()
   cursor.execute(query)
   violations = cursor.fetchall()

   assert len(violations) == 0, (f"Found {len(violations)} customers sharing an email address "f"{violations}")

@pytest.mark.xfail(
      strict=True,
      reason= "Known database defect: 4 order items had 0 or negative quantities. Found using WHERE quantity < 1"
)
def test_every_order_item_has_atleast_one_quantity(db):
   query = """
        SELECT *
        FROM order_items
        WHERE quantity < 1;
    """

   cursor = db.cursor()
   cursor.execute(query)
   violations = cursor.fetchall()

   assert len(violations) == 0, (f"Found {len(violations)} Order items with less than one quantity: "f"{violations}")

def test_no_product_has_negative_stock(db):
   query = """
        SELECT *
        FROM products
        WHERE stock < 0;
    """

   cursor = db.cursor()
   cursor.execute(query)
   violations = cursor.fetchall()

   assert len(violations) == 0, (f"Found {len(violations)} products with negative stock: "f"{violations}")
@pytest.mark.xfail(
      strict=True,
      reason= "Known database defect: orders 11 and 36 have no order items. Found using NOT EXISTS"
)
def test_every_order_has_atleast_one_item(db):
   query = """
        SELECT O.id AS order_id
        FROM orders O
        WHERE NOT EXISTS (
           SELECT 1
           FROM order_items OI
           WHERE OI.order_id = O.id);
    """

   cursor = db.cursor()
   cursor.execute(query)
   violations = cursor.fetchall()

   assert len(violations) == 0, (f"Found {len(violations)} orders with less than one item: "f"{violations}")