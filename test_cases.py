import sqlite3
from datetime import datetime

connection = sqlite3.connect("ecommerce.db")
cursor = connection.cursor()

def test_invalid_order_id():

    print("\nTest Case 1: Invalid Order ID")

    query = """
    SELECT *
    FROM order_items
    WHERE order_id NOT IN (
        SELECT order_id
        FROM orders
    );
    """

    cursor.execute(query)

    result = cursor.fetchall()

    print(f"Invalid Order IDs Found: {len(result)}")



def test_invalid_discount():

    print("\nTest Case 2: Discount > 100")

    query = """
    SELECT *
    FROM order_items
    WHERE discount_percent > 100;
    """

    cursor.execute(query)

    result = cursor.fetchall()

    print(f"Invalid Discounts Found: {len(result)}")   


def test_zero_quantity():

    print("\nTest Case 3: Quantity = 0")

    query = """
    SELECT *
    FROM order_items
    WHERE quantity = 0;
    """

    cursor.execute(query)

    result = cursor.fetchall()

    print(f"Zero Quantity Records: {len(result)}") 



def test_future_orders():

    print("\nTest Case 4: Future Order Dates")

    today = datetime.today().strftime("%Y-%m-%d")

    query = """
    SELECT *
    FROM orders
    WHERE order_date > ?;
    """

    cursor.execute(query, (today,))

    result = cursor.fetchall()

    print(f"Future Orders Found: {len(result)}") 




if __name__ == "__main__":

    test_invalid_order_id()

    test_invalid_discount()

    test_zero_quantity()

    test_future_orders()

    connection.close()           