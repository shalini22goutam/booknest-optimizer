'''
Question 3

Sync versus async. Fetch the result count for several subjects two ways: one
at a time (sync), and all together with asyncio.gather and asyncio.to_thread (async).
Time both and print the two timings. Acceptance criteria: a sync version and an async version,
both timed; async is clearly faster across several calls. (Needs internet.)
'''

import logging
import requests
import time
import asyncio

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")

BASE = 'https://openlibrary.org/search.json'
SUBJECTS = ['python', 'java', 'spark']

'''
logging.info("Order %s total: %s %.2f (after %d%% discount)",
                     order.order_id, SETTINGS["currency"], discounted_price,
                     SETTINGS["discount_percent"])
'''

def get_books_count(subject):
    """
    Retrieve the number of books available for a subject.

    Sends an HTTP GET request to the Open Library Search API
    and returns the total number of books found.

    Args:
        subject (str): Subject to search for.

    Returns:
        int: Number of books found for the subject.
             Returns 0 if the request fails.
    """

    url = f"{BASE}?q={subject}"
    try:
        response = requests.get(url, timeout=10)
        total_books = len(response.json().get('docs'))
        return total_books
    except Exception:
        logging.exception("Failed to retrieve books for subject '%s'.", subject)
        return 0
       
def sync_fetch():
    """
    Retrieve book counts synchronously.

    Processes each subject one after another and return the total books count for all subjects.
    """

    logging.info("Starting synchronous API requests.")
    result_count = 0
    for subject in SUBJECTS:
        count = get_books_count(subject)
        result_count += count
    
    return result_count

async def async_fetch(subject):
    """
    Retrieve the book count asynchronously.

    Executes the blocking API request in a background
    thread using asyncio.to_thread().

    Args:
        subject (str): Subject to search for.

    Returns:
        int: Number of books found.
    """
    return await asyncio.to_thread(get_books_count, subject) 

async def fetch_all():
    """
    Retrieve book counts for multiple subjects concurrently.

    Creates asynchronous tasks for each subject and waits for all of them to complete using asyncio.gather().

    Returns:
        list: List of book counts for each subject.
    """

    logging.info("Starting asynchronous API requests.")

    tasks = [async_fetch(subject) for subject in SUBJECTS]

    return await asyncio.gather(*tasks)


def main():
    """
    Compare synchronous and asynchronous API execution.
    Measures the execution time for both approaches and prints the elapsed time for comparison.
    """

    logging.info("Starting synchronous vs asynchronous comparison.")

    start_sync = time.perf_counter()
    sync_count = sync_fetch()
    end_sync= time.perf_counter()

    logging.info("Synchronous execution completed in %.2f seconds. Total books: %d.", end_sync - start_sync, sync_count)

    start_async= time.perf_counter()
    async_counts = asyncio.run(fetch_all())
    total_async_count = sum(async_counts)
    end_async = time.perf_counter()

    logging.info("Asynchronous execution completed in %.2f seconds. Total books: %d.", end_async - start_async, total_async_count)

    logging.info("Execution time comparison - Sync: %.2f seconds, Async: %.2f seconds.", end_sync - start_sync, end_async - start_async)

    logging.info("Comparison completed successfully.")

if __name__ == "__main__":
    main()