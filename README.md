# Sales Data Analyzer

A Python-based automated sales reporting script that cleans and processes e-
commerce order data from a CSV file using the Pandas library.

## Features
* **Automated Data Cleaning:** Uses Pandas `to_numeric()` to automatically
intercept missing values or bad data (like text strings) and safely skip them
without crashing.
* **Smart Reporting:** Automatically calculates total valid orders, total
generated revenue, and groups the revenue breakdown by city.
## Tech Stack
* Python 3
* Pandas Library

## Setup Instructions
1. Place your data file named `orders.csv` inside the project folder.
2. Run the main script:
   ```bash
   python logic.py
   # Learning Git Branching Like A Pro