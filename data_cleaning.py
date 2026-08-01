import pandas as pd
import os

os.makedirs("cleaned_data", exist_ok=True)

orders_df = pd.read_csv("raw_data/orders.csv")
products_df = pd.read_csv("raw_data/products.csv")
customers_df = pd.read_csv("raw_data/customers.csv")
order_items_df = pd.read_csv("raw_data/order_items.csv")


print("working")


# clean_orders fn

def clean_orders():

    global orders_df

    print("\nCleaning Orders Data...")

    # Filling  missing customer IDs with 0
    orders_df["customer_id"] = orders_df["customer_id"].fillna(0)

    # Converting customer_id to integer
    orders_df["customer_id"] = orders_df["customer_id"].astype(int)

    # Fixing  mixed date formats
    orders_df["order_date"] = pd.to_datetime(
        orders_df["order_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    # Saving cleaned data
    orders_df.to_csv(
        "cleaned_data/orders_cleaned.csv",
        index=False
    )

    print("Orders cleaned successfully!")

   


def clean_products():

    global products_df

    print("\nCleaning Products Data...")

    # Removing extra spaces
    products_df["product_name"] = products_df["product_name"].str.strip()

    # Converting to Title Case
    products_df["product_name"] = products_df["product_name"].str.title()

    # Saving cleaned file
    products_df.to_csv(
        "cleaned_data/products_cleaned.csv",
        index=False
    )

    print("Products cleaned successfully!")    



def validate_emails():

    global customers_df

    print("\nValidating Customer Emails...")

    invalid_emails = customers_df[
        ~customers_df["email"].str.contains("@", na=False)
    ]

    invalid_customer_ids = invalid_emails["customer_id"].tolist()

    print("Invalid Customer IDs:")
    print(invalid_customer_ids)

    print(f"Total Invalid Emails: {len(invalid_customer_ids)}")
    return invalid_customer_ids




def check_referential_integrity():

    global orders_df
    global order_items_df

    print("\nChecking Referential Integrity...")

    valid_order_ids = set(orders_df["order_id"])

    invalid_orders = order_items_df[
        ~order_items_df["order_id"].isin(valid_order_ids)
    ]

    print(f"Invalid Order References: {len(invalid_orders)}")

    return invalid_orders



# Calling th fn
if __name__ == "__main__":

    clean_orders()
    clean_products()

    invalid_customer_ids = validate_emails()

    invalid_orders = check_referential_integrity()

    with open("reports/data_quality_report.txt", "w") as report:

        report.write("========== DATA QUALITY REPORT ==========\n\n")

        report.write(
            f"Missing Customer IDs Fixed : {orders_df['customer_id'].eq(0).sum()}\n"
        )

        report.write(
            f"Products Cleaned : {len(products_df)}\n"
        )

        report.write(
            f"Invalid Emails Found : {len(invalid_customer_ids)}\n"
        )

        report.write(
            f"Invalid Order References : {len(invalid_orders)}\n"
        )

        report.write("\n=========================================")

    print("\nData Quality Report Generated Successfully!")


