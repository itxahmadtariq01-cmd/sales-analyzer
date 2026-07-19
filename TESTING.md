# Testing Report

## Test Case: Handling Faulty Data Rows

### Input Data Profile (`orders.csv`):
* Valid records with proper numeric values and city attributes.
* Missing values / blank fields in the `amount` column.
* Invalid non-numeric data types (e.g., text instead of numbers in the amount field).

### Execution Results
* **Robust Execution:** The script initialized smoothly using `pd.to_numeric(errors='coerce')`.
* **Error Log Output:** Every invalid row was caught by `isna()` and flagged on the terminal as a skipped order.
* **Accuracy:** Bad records were successfully purged via `dropna()`, leaving only clean rows (`df_clean`) for calculation.
* **Final Status:** Total Revenue and City-wise breakdowns matched calculation parameters exactly. No application crash occurred.