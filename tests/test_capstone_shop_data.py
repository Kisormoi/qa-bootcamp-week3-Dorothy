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

    assert len(violations) == 0, (f"found {len(violations)} order total amount that does not match the sum of its order item costs : "f"{violations}")