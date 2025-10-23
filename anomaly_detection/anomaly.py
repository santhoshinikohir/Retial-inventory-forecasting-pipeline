import pandas as pd
import numpy as np
import os

def load_inventory_data(path):
    return pd.read_csv(path)

def detect_anomalies(inventory_df, threshold=0.3):
    anomalies = []
    mean_stock = inventory_df['stock_on_hand'].mean()
    for _, row in inventory_df.iterrows():
        deviation = (row['stock_on_hand'] - mean_stock) / mean_stock
        deviation_pct = deviation * 100
        if abs(deviation) > threshold:
            status = 'Overstock' if deviation > 0 else 'Reorder'
            anomalies.append((row['product_id'], row['product_name'], row['stock_on_hand'], 'Yes', status, f"{deviation_pct:+.1f}%"))
        else:
            anomalies.append((row['product_id'], row['product_name'], row['stock_on_hand'], 'No', 'Normal', f"{deviation_pct:+.1f}%"))
    return anomalies

if __name__ == "__main__":
    # Always resolve path relative to project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..'))
    inventory_path = os.path.join(project_root, 'data', 'inventory_sample.csv')
    inventory_df = load_inventory_data(inventory_path)
    # Import forecast_demand and sales data for forecasted sales
    import sys
    import_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    if import_path not in sys.path:
        sys.path.insert(0, import_path)
    from forecasting.forecast import forecast_demand, load_sales_data
    sales_path = os.path.join(import_path, 'data', 'sales_sample.csv')
    sales_df = load_sales_data(sales_path)

    # For each product, get 7-day forecast sum
    forecast_map = {}
    for pid in inventory_df['product_id']:
        pred = forecast_demand(sales_df, pid)
        forecast_map[pid] = pred.sum() if pred is not None else 0

    anomalies = detect_anomalies(inventory_df)
    if anomalies:
        print(f"{'Product ID':<10} {'Product Name':<15} {'Stock':<7} {'Forecast':<9} {'Anomaly':<8} {'Status':<8} {'Reason':<18}")
        print('-' * 75)
        for pid, name, stock, detected, status, reason in anomalies:
            forecast_val = forecast_map.get(pid, 0)
            print(f"{pid:<10} {name:<15.13} {stock:<7} {forecast_val:<9.2f} {detected:<8} {status:<8} {reason:<18}")
    else:
        print("No anomalies detected.")
