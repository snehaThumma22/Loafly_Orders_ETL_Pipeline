"""To avoid circular imports, we put some helper functions here.
   They are used by models.py.
   They clean the data and apply discounts."""

import os

def clean_price(text):
    """Convert a price string to a float, cleaning commas."""
    return float(text.strip().replace(",", ""))

def apply_discount(price, percentage):
    """Apply a discount to the total."""
    return price - price * percentage / 100

# # Verify the functions work as expected
# print(clean_price("1,234.56"))  # returns 1234.56
# print(apply_discount(100, 10))  # returns 90.0
# print(clean_price(None))



def load_env(file_path):
    """Load environment variables from a .env file."""
    
    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()
            key, value = line.split("=", 1)
            os.environ[key] = value

    