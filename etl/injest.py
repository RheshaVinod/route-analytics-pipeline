import pandas as pd

def ingest_restaurant_data(path="data/restaurants.csv"):
    return pd.read_csv(path)
