''' 
Question 1

APIs. Write a function get_books(subject, page) that calls the Open Library
1. search API with requests and returns a list of books, each with its title, author, first publish
year and rating. Give the call a timeout and wrap it in try/except so a failed call does not
crash the script. Acceptance criteria: get_books returns a list of book dicts; the request has a
timeout and error handling; running the script prints a few books.
'''

import requests
import logging
import json

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")

BASE = 'https://openlibrary.org/search.json'

JSON_FILE_PATH = 'src_booknest/offline_books.json'

def get_offline_books():
    """
    Load book data from a local JSON file.

    This function serves as a fallback when the Open Library API
    is unavailable or the API request fails.

    Returns:
        list: A list of book dictionaries loaded from
            'offline_books.json'.
    """

    logging.info("Loading books from offline JSON file.")
    with open(JSON_FILE_PATH, "r") as file:
        return json.load(file)

def get_books(subject, page):
    """
    Retrieve books for a given subject from the Open Library Search API.

    The function sends an HTTP GET request with a timeout and returns
    the list of books from the API response. If the request fails for
    any reason, it loads book data from a local JSON file instead.

    Args:
        subject (str): Subject to search for.
        page (int): Page number of the search results.

    Returns:
        list: A list of book dictionaries containing book details.
    """

    logging.info("Fetching books for subject='%s', page=%d.", subject, page)

    fields = 'title, author_name, first_publish_year, ratings_average'
    url = f"{BASE}?q={subject}&page={page}&fields={fields}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json().get('docs',[])
    except Exception:
        logging.exception("API request failed. Loading books from offline JSON.")
        return get_offline_books()

def main():
    """
    Execute the book retrieval workflow.

    Fetches books for a predefined subject and page number,
    then prints the title, author, first publish year, and
    average rating for each book.
    """

    logging.info("Starting book retrieval process.")
    subject = 'python'
    page = 1
    books = get_books(subject, page)
    logging.info("Retrieved %d books.", len(books))
    logging.info("Printing book details.")
    for book in books:
        print(
            f"Book's title is {book.get('title')}. "
            f"It was written by {book.get('author_name')} "
            f"in {book.get('first_publish_year')}. "
            f"Its rating is {book.get('ratings_average', 0)}."
        )
    logging.info("Book retrieval completed successfully.")

if __name__ == "__main__":
    main()