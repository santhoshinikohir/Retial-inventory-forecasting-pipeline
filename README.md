# Retail Inventory Forecasting

This project provides a modular system for:
- Collecting inventory and sales data
- Forecasting future demand
- Automating reorder suggestions
- Detecting anomalies in inventory
- Targeting cycle counts for problem areas

## Structure
- `data/`: Example inventory and sales data
- `forecasting/`: Demand forecasting logic
- `reorder/`: Automated reorder suggestions
- `anomaly_detection/`: Anomaly detection in inventory
- `cycle_counting/`: Targeted cycle counting logic

## Setup
1. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
2. Run modules as needed, e.g.:
   ```sh
   python forecasting/forecast.py
   python reorder/reorder.py
   python anomaly_detection/anomaly.py
   python cycle_counting/cycle_count.py
   ```

## Notes
- Example data is provided in `data/`.

## Using Live Data

To use live data instead of the provided examples:

1. **Format your data:**
   - Inventory data should be a CSV file with columns: `product_id`, `product_name`, `stock_on_hand`.
   - Sales data should be a CSV file with columns: `date`, `product_id`, `units_sold`.
   - Ensure column names and data types match the examples in `data/`.

2. **Replace the example files:**
   - Overwrite `data/inventory_sample.csv` and `data/sales_sample.csv` with your own files, or update the file paths in the scripts if your files are named differently.

3. **Automate data collection (optional):**
   - Integrate with your POS, ERP, or inventory management system to export or sync data regularly.
   - You can write scripts to fetch data from APIs or databases and save as CSV.

4. **Run the modules:**
   - The scripts will use your live data for forecasting, reorder suggestions, anomaly detection, and cycle counting.

If you need help with a specific data source or integration, let us know!
