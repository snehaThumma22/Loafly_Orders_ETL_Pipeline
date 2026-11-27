
"""This module defines the Order class, which represents a customer's order.
   It provides methods to add items to the order and calculate the total price after applying a discount.
   The module also imports helper functions for cleaning price strings and applying discounts.
   To avoid circular imports, the helper functions are placed in a separate module (helper.py).
   The Order's class is used in transforming raw order data into structured order objects, which can then be processed further."""

from .helper import clean_price, apply_discount #relative import

class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.items = []

    def add_item(self, name, price):
        price = clean_price(price)  # cleaning
        self.items.append((name, price))

    def total(self, percentage):
        return apply_discount(sum(price for name, price in self.items), percentage)


# # Verify the functions work as expected
# order1 = Order("123", "Alice")
# order1.add_item("Widget", "19.99")
# order1.add_item("Gadget", "29.99")
# print(order1.total(20))  # returns 39.98
