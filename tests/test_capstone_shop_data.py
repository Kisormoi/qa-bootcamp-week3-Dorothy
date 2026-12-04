import pytest
# TEST CASE:
# 
# 1.: Every order item should correspond to an existing product.
# Expected Result: No order items should reference non-existent products.
# Actual Result: No violations found (0 records returned).
# Status: PASSED

def test_every_order_item_correspond_to_existing_product(db):
    query = """
          SELECT
             oi.id AS order_item_id,
             oi.product_id
          FROM order_items oi
          LEFT JOIN products p
              ON oi.product_id = p.id
          WHERE p.id IS NULL;
     """
    cursor =db.cursor()
    cursor.execute(query)
    violations = cursor.fetchall()

    assert len(violations) == 0, (f"found {len(violations)} order items without an existing product: "f"{violations}")

    # TEST CASE:
    #
     # 2: Order total amount must match the sum of its order item costs.
     # Expected Result: The recorded order total should match the
#                  calculated order item costs, within 0.01 tolerance.
# Actual Result: Order 57 has a recorded total of 477.90,
#                but its calculated total is 467.90.
#                Difference: 10.00.
# Status: FAILED

@pytest.mark.xfail(
      strict=True,
      reason= "Known database defect: order 57 recorded a total of 477.9 but the calculated order item costs 467.90. Found using GROUP BY"
)
def test_order_total_amount_must_match_sum_of_its_order_item_costs(db):
    query = """
          SELECT
             o.id AS order_id,
             o.total AS recorded_total,
             SUM(oi.quantity * oi.unit_price) AS calculated_total
         FROM orders o
         JOIN order_items oi
             ON o.id = oi.order_id
         GROUP BY o.id, o.total
         HAVING ABS(
             o.total - SUM(oi.quantity * oi.unit_price)
         ) > 0.01;

     """

    cursor =db.cursor()
    cursor.execute(query)
    violations = cursor.fetchall()

    assert len(violations) == 0, (f"found {len(violations)} order total amount that does not match the calculated sum of its order items : "f"{violations}")