import pandas as pd
import sqlalchemy

def fetch_inventory(engine, query, out_csv):
    df = pd.read_sql(query, engine)
    df.to_csv(out_csv, index=False)
    print(f"Inventory data saved to {out_csv}")

def fetch_sales(engine, query, out_csv):
    df = pd.read_sql(query, engine)
    df.to_csv(out_csv, index=False)
    print(f"Sales data saved to {out_csv}")

if __name__ == "__main__":
    # Example connection string for MySQL: 'mysql+pymysql://user:password@host/dbname'
    # Example connection string for PostgreSQL: 'postgresql://user:password@host/dbname'
    conn_str = input("Enter your DB connection string: ")
    engine = sqlalchemy.create_engine(conn_str)
    inventory_query = input("Enter SQL for inventory (columns: product_id, product_name, stock_on_hand): ")
    sales_query = input("Enter SQL for sales (columns: date, product_id, units_sold): ")
    fetch_inventory(engine, inventory_query, "inventory_sample.csv")
    fetch_sales(engine, sales_query, "sales_sample.csv")
