
"""This module provides a function to read raw order data from a CSV file.
   The read_raw_orders function reads the CSV file specified by the file_path argument,
   and returns a list of dictionaries, where each dictionary represents a row in the CSV file.
   Each dictionary contains the columns - order id, customer, item_name, and item_price."""

import csv
import logging

logger = logging.getLogger(__name__)

# read today's raw orders
def read_raw_orders(file_path):
    logger.info("Extraction process started for file: %s", file_path)

    rows = []
    with open(file_path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(row)
            
    logger.info("Extraction process completed. Total rows extracted: %d", len(rows))
    return rows