--Checks every order must belong to a customer that exists.

SELECT O.id, O.customer_id 
FROM orders O 
LEFT JOIN customers C ON O.customer_id = C.id 
WHERE C.id IS NULL;

--Checks no two customers share an email address..
SELECT name, email
FROM customers
WHERE email IN (
    SELECT email
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1
);

--Checks every order item has a quantity of at least 1.

SELECT *
FROM order_items
WHERE quantity < 1;

--checks no product has negative stock.

SELECT *
FROM products
WHERE stock < 0;

--Checks every order has at least one item.

SELECT O.id AS order_id
FROM orders O
WHERE NOT EXISTS (
    SELECT 1
    FROM order_items OI
    WHERE OI.order_id = O.id
);