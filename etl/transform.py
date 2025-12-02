import pandas as pd
import math

def calculate_distance(lat1, lon1, lat2, lon2):
    # Simple Euclidean distance for demo
    return math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2)

def transform_restaurant_data(df: pd.DataFrame, user_lat=40.748, user_lon=-73.985):
    df["distance"] = df.apply(
        lambda row: calculate_distance(user_lat, user_lon, row["lat"], row["lon"]),
        axis=1
    )
    df = df.sort_values("distance")
    return df
