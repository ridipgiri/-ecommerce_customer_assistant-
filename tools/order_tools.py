import json

def get_order_status(order_id):

    with open("database/orders.json", "r") as file:
        orders = json.load(file)

    for order in orders:
        if order["order_id"].upper() == order_id.upper():

            return f"""
Order ID: {order['order_id']}

Product: {order['product']}

Status: {order['status']}

Expected Delivery: {order['expected_delivery']}
"""

    return "Order ID not found."