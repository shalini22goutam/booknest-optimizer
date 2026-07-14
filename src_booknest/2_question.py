'''
Question 2

Ingestion: pagination and incremental. Loop through the pages to pull the
books for a subject (a full load, with a sensible page cap). Then keep a watermark (the
newest publish year you saw) and show how the next run would pull only books newer than
that (incremental). Acceptance criteria: a loop that pages until an empty page or the cap; a full-
load count; a watermark and an incremental filter that uses it.
'''

import requests
import logging
import json

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")


BASE = 'https://openlibrary.org/search.json'
PAGE_SIZE = 50
SUBJECT = 'python'
PAGE_CAP = 10
JSON_FILE_PATH = 'src_booknest/offline_books.json'

def get_offline_books():
    """
    Load book data from a local JSON file.

    This function is used as a fallback when the API request fails.

    Returns:
        list: List of book dictionaries loaded from
            'offline_books.json'.
    """

    logging.info("Loading books from offline JSON file.")
    with open(JSON_FILE_PATH, "r") as file:
        return json.load(file)

def fetch_books(page):
    """
    Retrieve a single page of books from the Open Library API.

    Args:
        page (int): Page number to retrieve.

    Returns:
        list | None:
            List of books if the request succeeds,
            otherwise None.
    """
    url = f"{BASE}?q={SUBJECT}&page={page}&limit={PAGE_SIZE}&fields=title, author_name, first_publish_year"
    try:
        response = requests.get(url, timeout=10)
        books = response.json().get('docs',[])
        logging.info( "Retrieved %d books from page %d.", len(books), page)

        return books
    except Exception as e:
        logging.exception("Failed to retrieve page %d from the Open Library API.", page, e)
        logging.warning("API unavailable. Switching to offline data.")
        return None

def load_books(watermark=None):
    """
    Load books using pagination.

    Performs either a full load or an incremental load depending on whether a watermark is provided.

    Args:
        watermark (int, optional):
            Latest publish year processed in the previous run.
            If provided, only books with a newer publish year
            are returned.

    Returns:
        list: List of books retrieved during the load.
    """

    books_list = []
    page = 1
    while page <= PAGE_CAP:
        logging.info("Processing page %d.", page)
        books = fetch_books(page)
        if books is None:
            offline_books = get_offline_books()
            books_list.extend(offline_books)
            break

        if not books:
            logging.info("No books found on page %d. Stopping pagination.",page)
            break

        logging.info("Retrieved %d books from page %d.", len(books), page)

        if watermark is None:
            logging.info("Starting full load.")
            books_list.extend(books)
        else:
            logging.info("Starting incremental load using watermark %d.", watermark)
            books_list.extend(
                [
                    book
                    for book in books
                    if book.get("first_publish_year") is not None
                    and book["first_publish_year"] > watermark
                ]
            )

        page+=1

    logging.info("Load completed. Total books collected: %d.",len(books_list))
    
    return books_list


def main():
    """
    Execute the full and incremental ingestion workflow.

    Performs a full load, determines the latest publish year
    as the watermark, and then executes an incremental load
    using that watermark.
    """
    logging.info("Starting ingestion workflow.")

    all_books = load_books()

    logging.info("Full load completed with %d books.", len(all_books))

    publish_years = [
        int(book["first_publish_year"])
        for book in all_books
        if book.get("first_publish_year") is not None
    ]

    watermark = max(publish_years)

    logging.info("Watermark established as %d.", watermark)

    incremental_books = load_books(watermark)

    logging.info("Incremental load returned %d new books.", len(incremental_books))

    for book in incremental_books:
        print(f"{book.get('title')} ({book.get('first_publish_year')})")

    logging.info("Ingestion workflow completed successfully.")

if __name__ == "__main__":
    main()
