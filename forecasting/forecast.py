import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np
import os

def load_sales_data(path):
    return pd.read_csv(path)

def forecast_demand(sales_df, product_id, days=7):
    df = sales_df[sales_df['product_id'] == product_id].copy()
    if df.empty:
        print(f"Warning: No sales data for product {product_id}. Skipping forecast.")
        return None
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    df['day_num'] = (df['date'] - df['date'].min()).dt.days
    X = df[['day_num']]
    y = df['units_sold']
    model = LinearRegression().fit(X, y)
    future_days = np.arange(df['day_num'].max() + 1, df['day_num'].max() + 1 + days)
    # Pass as DataFrame with correct column name to avoid sklearn warning
    future_days_df = pd.DataFrame({'day_num': future_days})
    forecast = model.predict(future_days_df)
    return forecast

if __name__ == "__main__":
    # Always resolve path relative to project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..'))
    sales_path = os.path.join(project_root, 'data', 'sales_sample.csv')
    sales_df = load_sales_data(sales_path)
    # Load inventory to get product names
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..'))
    inventory_path = os.path.join(project_root, 'data', 'inventory_sample.csv')
    inventory_df = pd.read_csv(inventory_path)
    id_to_name = dict(zip(inventory_df['product_id'], inventory_df['product_name']))

    print(f"{'Product ID':<12} {'Product Name':<25} {'Past Avg Sales':<15} {'Day':<5} {'Forecasted Sales':<16}")
    print('-' * 77)
    for pid in sales_df['product_id'].unique():
        pred = forecast_demand(sales_df, pid)
        name = id_to_name.get(pid, "Unknown")
        past_sales = sales_df[sales_df['product_id'] == pid]['units_sold']
        past_avg = past_sales.mean() if not past_sales.empty else 0
        if pred is not None:
            for i, val in enumerate(pred, 1):
                print(f"{pid:<12} {name:<25} {past_avg:<15.2f} {i:<5} {val.round(2):<16}")
