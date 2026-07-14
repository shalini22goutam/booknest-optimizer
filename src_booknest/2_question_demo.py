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

def get_offline_response():
    """
    Load book data from a local JSON file.

    This function acts as a fallback when the API request fails.

    Returns:
        list: A list of book dictionaries loaded from
            'offline_books.json'.
    """
     
    with open(JSON_FILE_PATH, "r") as file:
        logging.info("Loading books from offline JSON file.")
        return json.load(file)

def fetch_books(page):
    """
    Retrieve a single page of books from the Open Library Search API.

    Args:
        page (int): Page number to retrieve.

    Returns:
        list | None:
            List of book dictionaries if the request succeeds,
            otherwise None.
    """

    logging.info("Fetching page %d from Open Library API.", page)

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

def load_books(watermark=None, page=1, page_cap=3):
    """
    Load books using paginated API requests.

    Performs either a full load or an incremental load depending
    on whether a watermark is provided. Pagination stops when an
    empty page is encountered or the configured page limit is reached.

    Args:
        watermark (int, optional):
            Latest processed publish year. If provided,
            only books published after this year are returned.
        page (int, optional):
            Starting page number.
        page_cap (int, optional):
            Maximum page number to process.

    Returns:
        tuple:
            - list: Retrieved books.
            - int: Last processed page.
            - int: Current page cap.
    """
     
    logging.info("Starting Full Load.")
    
    books_list = []
    while page <= page_cap:
        logging.info("Processing page %d.", page)
        books = fetch_books(page)
        if books is None:
            books = get_offline_response()
            books_list.extend(books)
            break

        if not books:
            logging.info("No books found on page %d. Stopping pagination.",page)
            break

        print(f"Page {page}: Retrieved {len(books)} books")

        if watermark is None:
            logging.info("Starting full load.")
            books_list.extend(books)
        else:
            logging.info("Starting incremental load from page %d using watermark %d.", page, watermark)
            books_list.extend(
                [
                    book
                    for book in books
                    if book.get("first_publish_year") is not None
                    and book["first_publish_year"] > watermark
                ]
            )

        page+=1

    logging.info("Load completed. %d books collected.", len(books_list))
    
    return books_list, page, page_cap


def main():
    """
    Execute the full and incremental ingestion workflow.

    Performs a paginated full load, computes the latest
    publish year as the watermark, and simulates a subsequent
    incremental load starting from the next page.
    """

    logging.info("Starting ingestion workflow.")

    all_books, last_page, page_cap = load_books()

    logging.info("Full load completed with %d books.", len(all_books))

    publish_years = [
        book["first_publish_year"]
        for book in all_books
        if book.get("first_publish_year") is not None
    ]

    watermark = max(publish_years)

    logging.info("Latest publish year (watermark): %d.", watermark)

    incremental_books,last_page, page_cap = load_books(watermark,last_page,page_cap+2)

    logging.info("Incremental load completed with %d new books.", len(incremental_books))

    for book in incremental_books:
        print(f"{book.get('title')} ({book.get('first_publish_year')})")

    logging.info("Ingestion workflow completed successfully.")

if __name__ == "__main__":
    main()
