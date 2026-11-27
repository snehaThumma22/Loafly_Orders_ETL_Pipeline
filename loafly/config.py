"""This module contains configuration settings for the Loafly application.
   It defines a dictionary named SETTINGS that holds the file path for the raw orders CSV file and
   the discount percentage to be applied to the total order price. These settings can be easily modified
   to change the behavior of the application without altering the code in other modules.
   """


SETTINGS = { 
    "filepath": "raw_orders.csv",
    "discount_percentage": 10,
    "currency": "INR",
    "retry_count": 3,
    "log_file_name": "loafly.log",
    "logging_level": "INFO",
    "log_format": "%(asctime)s - %(levelname)s - %(message)s",
    "log_file_mode": "a",
    "log_date_format": "%Y-%m-%d %H:%M:%S",
    "retry_delay": 5,
    "env_file_path": ".env",
}