# Scalero Data Analysis

This repository contains a Python script for performing key data analysis tasks on three CSV files: `Product.csv`, `Revenue.csv`, and `Campaign Performance.csv`. The script processes this data to generate several insights and saves all results into a single Excel file with multiple sheets.

### Files
* `Sorting.py`: The main script for running the analysis.
* `Product.csv`: Contains product-related data.
* `Revenue.csv`: Contains revenue and order data.
* `Campaign Performance.csv`: Contains marketing campaign performance metrics.

### What the Script Does

The script `Sorting.py` performs the following analyses:
* Identifies the top 10 and bottom 10 products based on revenue.
* Calculates the total revenue per month.
* Analyzes campaign performance over the last 12 months.
* Calculates the Average Order Value (AOV) for the last 12 months.
* Saves all the results into a single Excel file named `Data_Analysis_Results.xlsx` with separate sheets for each analysis.

### How to Run the Script

1.  **Prerequisites:** Ensure you have Python installed.
2.  **Dependencies:** Install the required Python libraries using pip:
    ```bash
    pip install pandas openpyxl
    ```
3.  **File Setup:** Place the `Sorting.py` script and the three CSV files (`Product.csv`, `Revenue.csv`, and `Campaign Performance.csv`) in the same directory.
4.  **Execution:** Run the script from your terminal:
    ```bash
    python data_analysis.py
    ```

After successful execution, a file named `Data_Analysis_Results.xlsx` will be created in the same directory.