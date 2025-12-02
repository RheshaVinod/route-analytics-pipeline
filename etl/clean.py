import pandas as pd

def clean_restaurant_data(df: pd.DataFrame):
    # Remove rows with missing or invalid lat/lon
    df = df.dropna(subset=["lat", "lon", "rating"])
    
    # Remove invalid entries
    df = df[pd.to_numeric(df["lat"], errors="coerce").notnull()]
    df = df[pd.to_numeric(df["lon"], errors="coerce").notnull()]

    # Convert types
    df["lat"] = df["lat"].astype(float)
    df["lon"] = df["lon"].astype(float)
    df["rating"] = df["rating"].astype(float)

    return df
