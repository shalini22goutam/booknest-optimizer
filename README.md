# Booknest Optimizer

## Overview

Booknest Optimizer is a Python project developed as part of the **Codebasics Data Engineering Bootcamp**. The project demonstrates production-oriented Python programming concepts through six independent exercises covering API integration, incremental data ingestion, concurrency, multiprocessing, memory optimization, and automated testing.

The project uses the Open Library API and a sample sales dataset to simulate real-world data engineering workflows.

Assignment walkthrough link : https://drive.google.com/drive/folders/18Y1uYlN1mrlzrxd6-vVsJuqG1Yl2RrTb?usp=sharing

---

## Technologies Used

- Python 3
- Requests
- Pandas
- Asyncio
- Concurrent Futures
- Pytest
- Logging

---

## Project Structure

```
booknest-optimizer/
│
├── src_booknest/
│   ├── 1_question.py
│   ├── 2_question.py
│   ├── 3_question.py
│   ├── 4.questions.py
│   ├── 5.question.py
│   ├── 6.question.py
│   └── offline_books.json
│
├── pricing_module/
│   ├── pricing.py
│   └── test_pricing.py
│
├── data/
│   └── sales.csv
│
├── requirements.txt
└── README.md
```

---

## Key Concepts Demonstrated

- REST API Integration
- Pagination
- Incremental Loading
- Watermarking
- Exception Handling
- Logging
- Asynchronous Programming
- Multiprocessing
- Memory Optimization
- Chunk Processing
- Unit Testing with Pytest
- Python Best Practices

---

## How to Run

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the environment

**macOS/Linux**

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install requests pandas pytest
```
### Verify installed dependencies

python -c "import requests, pandas, pytest; print('ready')"

### Run individual solutions

```bash
python src_booknest/1_question.py
python src_booknest/2_question.py
python src_booknest/3_question.py
python src_booknest/4.questions.py
python src_booknest/5.question.py
python src_booknest/6.question.py
```

### Run unit tests

```bash
pytest
```

---

## Highlights

- Robust API integration with offline fallback
- Incremental data ingestion using watermarking
- Performance comparison between synchronous and asynchronous execution
- Parallel processing using multiple CPU cores
- Memory-efficient processing of large datasets
- Comprehensive automated testing with pytest

---

## Author

**Shalini Goutam**

