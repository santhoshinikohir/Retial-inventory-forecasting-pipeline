import pandas as pd
import requests

def fetch_and_save(url, out_csv, record_path=None):
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    if record_path:
        for key in record_path.split('.'):
            data = data[key]
    df = pd.DataFrame(data)
    df.to_csv(out_csv, index=False)
    print(f"Data from {url} saved to {out_csv}")

if __name__ == "__main__":
    inventory_url = input("Enter inventory API URL: ")
    sales_url = input("Enter sales API URL: ")
    # If your JSON is nested, provide the record path (e.g., 'data.items')
    inventory_path = input("Enter record path for inventory (or leave blank): ") or None
    sales_path = input("Enter record path for sales (or leave blank): ") or None
    fetch_and_save(inventory_url, "inventory_sample.csv", inventory_path)
    fetch_and_save(sales_url, "sales_sample.csv", sales_path)
