import sqlite3
import pandas as pd

def load_to_db(df: pd.DataFrame):
    conn = sqlite3.connect("restaurants.db")
    df.to_sql("restaurants", conn, if_exists="replace", index=False)
    conn.close()
