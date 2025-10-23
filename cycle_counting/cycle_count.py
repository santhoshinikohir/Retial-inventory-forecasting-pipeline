import pandas as pd
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from anomaly_detection.anomaly import detect_anomalies, load_inventory_data

def target_cycle_counts(inventory_df):
    anomalies = detect_anomalies(inventory_df)
    return anomalies

if __name__ == "__main__":
    # Always resolve path relative to project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..'))
    inventory_path = os.path.join(project_root, 'data', 'inventory_sample.csv')
    inventory_df = load_inventory_data(inventory_path)
    targets = target_cycle_counts(inventory_df)
    if targets:
        print(f"{'Product ID':<12} {'Product Name':<25} {'Stock On Hand':<15} {'Forecast (7d)':<15} {'Anomaly Detected':<18} {'Status':<10}")
        print('-' * 105)
        for row in targets:
            # row: (pid, name, stock, detected, status) or (pid, name, stock, forecast, detected, status)
            if len(row) == 6:
                pid, name, stock, forecast, detected, status = row
            elif len(row) == 5:
                pid, name, stock, detected, status = row
                forecast = ''
            else:
                pid, name, stock = row[:3]
                forecast = detected = status = ''
            print(f"{pid:<12} {name:<25} {stock:<15} {forecast:<15} {detected:<18} {status:<10}")
    else:
        print("No cycle count targets.")
