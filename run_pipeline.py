"""This module runs the ETL (Extract, Transform, Load) pipeline for processing raw order data.
   It imports configuration settings from config.py, reads raw order data from a CSV file using the
   read_raw_orders function from extract.py, transforms the raw data into structured order objects using
   the process_orders function from transform.py, and saves the transformed order data using the save_order function from load.py.
   The main function orchestrates the ETL process by calling these functions in sequence, and it
   is executed when the script is run directly."""

from loafly.config import SETTINGS
from loafly.extract import read_raw_orders
from loafly.transform import process_orders
from loafly.load import save_order
from loafly.helper import load_env
import logging
import os

def main():
    # Set up once. Now every message is timestamped and carries a level.
    logging.basicConfig(filename=SETTINGS["log_file_name"], level=SETTINGS["logging_level"], format=SETTINGS["log_format"], 
                        filemode=SETTINGS["log_file_mode"], datefmt=SETTINGS["log_date_format"])
    logging.info("Starting ETL pipeline")

    # Load environment variables from .env file
    load_env(SETTINGS["env_file_path"])
    api_key = os.getenv("LOAFLY_API_KEY")
    if not api_key:
        logging.error("API KEY is missing, exiting the program.")
        return
    else:
        logging.info("API KEY loaded successfully")

    # Extract, Transform, Load (ETL) process
    rows = read_raw_orders(SETTINGS["filepath"]) #extraction 
    order_details = process_orders(rows, SETTINGS["discount_percentage"]) #transformation
    save_order(order_details, SETTINGS["currency"], SETTINGS["retry_count"], SETTINGS["retry_delay"]) #load or save

if __name__ == "__main__":
    main()
