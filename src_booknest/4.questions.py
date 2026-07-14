'''
Question 4

Serial versus parallel. Run a CPU-heavy per-genre scoring job serially,
then across cores with ProcessPoolExecutor and pool.map (parallel). Time both and confirm
the results match. Acceptance criteria: both versions timed; identical results either way; note
your machine's core count, and on a multi-core machine parallel is faster.
'''

import logging
import os
import time
import csv
from concurrent.futures import ProcessPoolExecutor

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")

TOTAL_CORES = os.cpu_count()
PATH = "data/sales.csv"

def create_genre_dict():
    """
    Read book sales data and group books by genre.

    Returns:
        dict: Dictionary where the key is the genre and the value is a list of books belonging to that genre.
    """
    logging.info("Loading sales data from '%s'.", PATH)

    genre_books = {}
    with open(PATH, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            genre = row['genre']
            if genre not in genre_books:
                genre_books[genre] = []
            genre_books[genre].append(row)
    
    logging.info("Loaded %d genres from the sales dataset.", len(genre_books))

    return genre_books

def score_book(book):
    """
    Calculate a CPU-intensive score for a book.

    The calculation intentionally performs repeated arithmetic operations to simulate a CPU-bound workload.

    Args:
        book (dict): Book record.

    Returns:
        float: Calculated score.
    """

    score = 0
    value = float(book["price"]) * int(book["quantity"]) * float(book["rating"])
    for i in range(2000):
            score += (value * i) % 97
    return score

def score_genre(item):
    """
    Calculate the total score for all books in a genre.

    Args:
        item (tuple): Tuple containing the genre name and list of books.

    Returns:
        tuple: Genre name, calculated score, and worker process ID.
    """
    
    genre, books = item
    logging.info('Processing genre: %s', genre)
    genre_score = sum([score_book(book) for book in books])

    return genre, genre_score
          
def main():
    """
    Compare serial and parallel execution. Measures execution time for both approaches, reports the worker processes used during
    parallel execution, and verifies that both implementations produce identical results.
    """

    logging.info("Logical CPU cores available: %d.", TOTAL_CORES)
    genre_books = create_genre_dict()

    logging.info("Starting serial processing.")
    start_serial = time.perf_counter()
    serial_results = [score_genre(item) for item in genre_books.items()]
    end_serial = time.perf_counter()

    logging.info("Serial processing completed in %.2f seconds.", end_serial - start_serial)

    logging.info("Starting parallel processing")
    start_parallel = time.perf_counter()

    with ProcessPoolExecutor(max_workers=TOTAL_CORES) as pool:
        parallel_results = list(pool.map(score_genre, genre_books.items()))

    end_parallel = time.perf_counter()

    logging.info("Parallel processing completed in %.2f seconds.", end_parallel - start_parallel)


    results_match = serial_results == parallel_results

    logging.info("Serial and parallel results match: %s", results_match)

if __name__ == "__main__":
    main()

        