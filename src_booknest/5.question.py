'''
Question 5

File streaming and memory. Stream sales.csv with
pd.read_csv(chunksize=...) to total revenue by genre without ever loading the whole file.
Then take one chunk and shrink its memory using float32 and the category type, and report
the memory before and after with memory_usage(deep=True). Acceptance criteria: a
chunked aggregate over the full file; a measurable memory reduction from the better data
types.
'''

import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(levelname)s  %(message)s")

def get_revenue():
    """
    Calculate total revenue by genre using chunked file processing.

    Reads the sales dataset in chunks to avoid loading the entire file into memory. Revenue is calculated for each chunk and
    aggregated across all genres.

    Returns:
        dict: Total revenue grouped by genre.
    """

    logging.info("Starting chunked revenue aggregation.")

    rows_seen = 0
    chunks_count =0 
    revenue_by_genre = {}
    for chunk in pd.read_csv('data/sales.csv', chunksize=50000):
        logging.info("Processing chunk containing %d rows.", len(chunk))
        rows_seen += len(chunk)
        chunks_count += 1
        chunk["revenue"] = chunk["price"] * chunk["quantity"]
        totals = chunk.groupby("genre")["revenue"].sum()
        for genre, revenue in totals.items():
            revenue_by_genre[genre] = revenue_by_genre.get(genre,0) + revenue

    logging.info("Processed %d rows from %d chunks across the dataset.", rows_seen, chunks_count)

    logging.info("Revenue aggregation completed successfully.")

    return revenue_by_genre

def get_revenue_optimized():
    """
    Demonstrate memory optimization for a DataFrame chunk. Reads a single chunk from the sales dataset, measures its memory usage, 
    converts selected columns to more efficient data types, and reports the memory savings.

    Returns: None
    """

    logging.info("Starting memory optimization demonstration.")
    for chunk in pd.read_csv('data/sales.csv', chunksize=50000):   
        before = chunk.memory_usage(deep=True).sum() / (1024**2)
        logging.info("Memory usage before optimization: %.4f MB.", before)

        chunk["sale_id"] = chunk["sale_id"].astype("int16")
        chunk["payment_type"] = chunk["payment_type"].astype("category")
        chunk["genre"] = chunk["genre"].astype("category")
        chunk["price"] = chunk["price"].astype("float32")
        chunk["quantity"] = chunk["quantity"].astype("int16")
        chunk["rating"] = chunk["rating"].astype("float32")
        chunk["sale_date"] = chunk["sale_date"].astype("datetime64[ns]")

        after = chunk.memory_usage(deep=True).sum() / (1024*1024)

        logging.info("Memory usage after optimization: %.4f MB.", after)
  
        logging.info("Memory reduced by %.4f MB (%.2f%%).", before - after,(1 - after / before) * 100)

        break
    logging.info("Memory optimization completed successfully.")

def main():
    """
    Execute the streaming and memory optimization workflow.
    Performs chunked revenue aggregation followed by a demonstration of DataFrame memory optimization.
    """

    logging.info("Starting streaming and memory optimization workflow.")

    revenue = get_revenue()

    print(revenue)

    get_revenue_optimized()

    logging.info("Workflow completed successfully.")


if __name__ == "__main__":
    main()