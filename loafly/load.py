"""This module loads the transformed order data into a database or other storage system."""

import logging
import time

from gateway import save_to_orders_api

logger = logging.getLogger(__name__)

def save_order(order_details, currency, retry_count, retry_delay):
    logger.info("Loading process started for %d orders", len(order_details))

    success_count = 0
    failure_count = 0
    for order_elements in order_details:
        order_id, customer, total = order_elements
        logger.info("Saving order %s for customer %s with total %s %s", order_id, customer, total, currency)
        
        result = execute_with_retries(save_to_orders_api, retry_count, retry_delay, order_id, total)
        if result is not None:
            success_count += 1
            logger.info("Order %s saved successfully with result: %s", order_id, result)
        else:
            failure_count += 1
            logger.error("Failed to save order %s", order_id)
    logger.info(
        "Loading process completed. Processed: %d, Success: %d, Failures: %d",
        len(order_details), success_count, failure_count
    )
    


def execute_with_retries(func, retry_count, retry_delay, *args, **kwargs):
    """Executes a function with retries in case of exceptions.

    Args:
        func (callable): The function to execute.
        retry_count (int): The number of times to retry the function in case of an exception.
        retry_delay (float): The delay between retries in seconds.
        *args: Positional arguments to pass to the function.
        
        **kwargs: Keyword arguments to pass to the function.

    Returns:
        The function's result if successful, or None if
        all attempts fail with ConnectionError.

    Notes:
        Only ConnectionError triggers retries.
        Other exceptions propagate to the caller.
    """
    max_attempts = retry_count+1 
    
    for attempt in range(1, max_attempts+1): # first call + 3 retries = 4 attempts
        try:
            return func(*args, **kwargs)
        except ConnectionError as e:

            if attempt == max_attempts:
                logger.error("All %d attempts failed for %s. Returning None.", max_attempts, func.__name__)
                return None
            logger.warning("Attempt %d/%d of %s failed with error: %s", attempt, max_attempts, func.__name__, str(e))
            time.sleep(retry_delay)