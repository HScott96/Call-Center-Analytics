import pandas as pd
from sqlalchemy import text
from database import engine

def main():
    with engine.connect() as connection:
        df = pd.read_sql_query(text('SELECT * FROM "Customer"'), connection)

    df.to_csv("customers.csv", index=False)
    print("Exported successfully!")

if __name__ == "__main__":
    main()