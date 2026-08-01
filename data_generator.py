import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta
import os

fake = Faker()


fake.name()
fake.email()
fake.city()

random.seed(42)
Faker.seed(42)

NUM_CUSTOMERS = 500
NUM_PRODUCTS = 500
NUM_ORDERS = 500
NUM_ORDER_ITEMS = 1000


os.makedirs("raw_data", exist_ok=True)

# Generating customer data

customers = []

for customer_id in range(1, NUM_CUSTOMERS + 1):

    name = fake.name()
    email = fake.email()
    phone = fake.phone_number()
    city = fake.city()

    customer_type = random.choice(
        ["REGULAR", "PREMIUM", "VIP"]
    )

    if random.random() < 0.02:
        email = email.replace("@", "")

    customers.append({
        "customer_id": customer_id,
        "customer_name": name,
        "email": email,
        "phone": phone,
        "city": city,
        "customer_type": customer_type
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    "raw_data/customers.csv",
    index=False
)

print("customers.csv created successfully!")


# Generating product data

products = []

categories = [
    "Electronics",
    "Clothing",
    "Home",
    "Books"
]

product_names = [
    "Laptop",
    "Smartphone",
    "Headphones",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Television",
    "Camera",
    "Printer",
    "Speaker",
    "Shirt",
    "Jeans",
    "Jacket",
    "Shoes",
    "T-Shirt",
    "Sofa",
    "Chair",
    "Table",
    "Lamp",
    "Bed",
    "Novel",
    "Notebook",
    "Dictionary",
    "Cookbook",
    "Backpack"
]

for product_id in range(1, NUM_PRODUCTS + 1):

    product_name = random.choice(product_names)
    category = random.choice(categories)
    unit_price = round(random.uniform(100, 5000), 2)

    if random.random() < 0.10:
        product_name = "  " + product_name.upper() + "  "

    
    products.append({
        "product_id": product_id,
        "product_name": product_name,
        "category": category,
        "unit_price": unit_price
    })

products_df = pd.DataFrame(products)

products_df.to_csv(
    "raw_data/products.csv",
    index=False
)

print("products.csv created successfully")

# Generating  Orders data

orders = []

for order_id in range(1, NUM_ORDERS + 1):

    customer_id = random.randint(1, NUM_CUSTOMERS)

    if random.random() < 0.05:
        customer_id = None

    order_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )

    if random.random() < 0.10:
        order_date = order_date.strftime("%d-%m-%Y")
    else:
        order_date = order_date.strftime("%Y-%m-%d")

    order_status = random.choice([
        "Pending",
        "Shipped",
        "Delivered",
        "Cancelled"
    ])

    orders.append({
        "order_id": order_id,
        "customer_id": customer_id,
        "order_date": order_date,
        "order_status": order_status
    })

orders_df = pd.DataFrame(orders)

orders_df.to_csv(
    "raw_data/orders.csv",
    index=False
)

print("orders.csv created successfully")

# Generating orders_item

order_items = []

for item_id in range(1, NUM_ORDER_ITEMS + 1):

    order_id = random.randint(1, NUM_ORDERS)
    product_id = random.randint(1, NUM_PRODUCTS)

    quantity = random.randint(1, 5)

    if random.random() < 0.03:
        quantity = -quantity

    unit_price = round(random.uniform(100, 5000), 2)

    discount_percent = random.choice([
        0,
        5,
        10,
        15,
        20,
        25
    ])

    delivery_status = random.choice([
        "Delivered",
        "Not Delivered"
    ])

    is_returned = random.choice([
        "Yes",
        "No"
    ])

    order_items.append({
        "item_id": item_id,
        "order_id": order_id,
        "product_id": product_id,
        "quantity": quantity,
        "unit_price": unit_price,
        "discount_percent": discount_percent,
        "delivery_status": delivery_status,
        "is_returned": is_returned
    })

order_items_df = pd.DataFrame(order_items)

order_items_df.to_csv(
    "raw_data/order_items.csv",
    index=False
)

print("order_items.csv created successfully!")