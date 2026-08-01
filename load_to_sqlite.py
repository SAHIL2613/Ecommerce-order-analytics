import sqlite3
import pandas as pd

connection = sqlite3.connect("ecommerce.db")

cursor = connection.cursor()

orders_df = pd.read_csv("cleaned_data/orders_cleaned.csv")
products_df = pd.read_csv("cleaned_data/products_cleaned.csv")
customers_df = pd.read_csv("raw_data/customers.csv")
order_items_df = pd.read_csv("raw_data/order_items.csv")


customers_df.to_sql(
    "customers",
    connection,
    if_exists="replace",
    index=False
)

products_df.to_sql(
    "products",
    connection,
    if_exists="replace",
    index=False
)

orders_df.to_sql(
    "orders",
    connection,
    if_exists="replace",
    index=False
)

order_items_df.to_sql(
    "order_items",
    connection,
    if_exists="replace",
    index=False
)


connection.commit()

tables = [
    "customers",
    "products",
    "orders",
    "order_items"
]

for table in tables:

    count = cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table} : {count} rows")

connection.close()

print("\nDatabase Loaded Successfully!")