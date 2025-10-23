import pandas as pd
import numpy as np
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from forecasting.forecast import forecast_demand, load_sales_data

def load_inventory_data(path):
    return pd.read_csv(path)

def suggest_reorder(inventory_df, sales_df, days=7, reorder_point=10):
    suggestions = []
    for _, row in inventory_df.iterrows():
        pid = row['product_id']
        forecast = forecast_demand(sales_df, pid, days)
        if forecast is None:
            continue
        total_forecast = forecast.sum()
        if row['stock_on_hand'] < total_forecast + reorder_point:
            qty = int(total_forecast + reorder_point - row['stock_on_hand'])
            suggestions.append((pid, row['product_name'], qty))
    return suggestions

if __name__ == "__main__":
    # Always resolve paths relative to project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..'))
    inventory_path = os.path.join(project_root, 'data', 'inventory_sample.csv')
    sales_path = os.path.join(project_root, 'data', 'sales_sample.csv')
    inventory_df = load_inventory_data(inventory_path)
    sales_df = load_sales_data(sales_path)
    suggestions = suggest_reorder(inventory_df, sales_df)
    if suggestions:
        print(f"{'Product ID':<12} {'Product Name':<25} {'Order Qty':<10}")
        print('-' * 50)
        for pid, name, qty in suggestions:
            print(f"{pid:<12} {name:<25} {qty:<10}")
    else:
        print("No reorder suggestions.")
