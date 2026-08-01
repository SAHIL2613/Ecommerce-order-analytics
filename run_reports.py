import sqlite3
from datetime import datetime, timedelta

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

print("E-Commerce Order Analytics")

report_type = input(
    "Enter report type (daily/weekly/monthly): "
).lower()
start_date = input(
    "Enter start date (YYYY-MM-DD): "
)
end_date = input(
    "Enter end date (YYYY-MM-DD): "
)

start = datetime.strptime(start_date, "%Y-%m-%d")
end = datetime.strptime(end_date, "%Y-%m-%d")

days = (end - start).days + 1

previous_start = start - timedelta(days=days)
previous_end = start - timedelta(days=1)


print("\nReport Type :", report_type)
print("Start Date :", start_date)
print("End Date   :", end_date)


previous_query = """
SELECT
    ROUND(
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ),
        2
    )
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE date(o.order_date)
BETWEEN ? AND ?;
"""

cursor.execute(
    previous_query,
    (
        previous_start.strftime("%Y-%m-%d"),
        previous_end.strftime("%Y-%m-%d")
    )
)

previous_revenue = cursor.fetchone()[0]


summary_query = """
SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ),
        2
    ) AS total_revenue,

    COUNT(DISTINCT o.customer_id) AS unique_customers

FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id

WHERE date(o.order_date)
BETWEEN ? AND ?;
"""

cursor.execute(
    summary_query,
    (start_date, end_date)
)

summary = cursor.fetchone()

print("\n========== REPORT SUMMARY ==========")

print(f"Total Orders      : {summary[0]}")
print(f"Total Revenue     : {summary[1]}")
print(f"Unique Customers  : {summary[2]}")

top_products_query = """
SELECT
    p.product_name,

    SUM(oi.quantity) AS total_quantity_sold

FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
JOIN orders o
    ON oi.order_id = o.order_id

WHERE date(o.order_date)
BETWEEN ? AND ?

GROUP BY
    p.product_id,
    p.product_name

ORDER BY total_quantity_sold DESC

LIMIT 3;
"""

cursor.execute(
    top_products_query,
    (start_date, end_date)
)

top_products = cursor.fetchall()

print("\nTop 3 Products")

for product in top_products:
    print(
        f"{product[0]} : {product[1]} units sold"
    )


#kjhgf

current_revenue = summary[1]

if previous_revenue is None:
    previous_revenue = 0

if current_revenue is None:
    current_revenue = 0

if previous_revenue == 0:
    percent_change = 0
else:
    percent_change = (
        (current_revenue - previous_revenue)
        / previous_revenue
    ) * 100


print("\nComparison with Previous Period")
print(f"Previous Revenue : {previous_revenue}")
print(f"Current Revenue  : {current_revenue}")
print(f"Percentage Change: {percent_change:.2f}%") 


connection.close()