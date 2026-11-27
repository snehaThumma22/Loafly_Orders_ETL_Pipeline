"""This module transforms raw order data into structured order objects.
   It processes the raw order data by grouping item rows into Order objects and calculating the total price after applying a discount.
   It returns a list of tuples containing the order id, customer name, and total price for each order.
   The module also imports the Order class from models.py to create Order objects."""

from .models import Order
import logging

logger = logging.getLogger(__name__)

def process_orders(rows, percentage):
    logger.info("Transformation process started")
    logger.info("Processing %d rows with discount percentage: %s", len(rows), percentage)


    #group the item rows into orders
    orders = {}
    for row in rows:
        oid = row["order_id"]
        if oid not in orders:
            orders[oid] = Order(oid, row["customer"])
        try:
            orders[oid].add_item(row["item_name"], row["item_price"])
        except (ValueError, AttributeError) as e:
            logger.warning("Skipped item %s for order %s due to error: %s", row.get("item_name", "Unknown"), oid, str(e))
        finally:
            logger.info("Checked item %s for order %s", row.get("item_name", "Unknown"), oid)

    # process every order
    order_details = []
    for order_data in orders.values():
        total = order_data.total(percentage)
        order_details.append((order_data.order_id, order_data.customer, total))

    logger.info("Transformation process completed. Total orders processed: %d", len(order_details))
    return order_details