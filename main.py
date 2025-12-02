from etl.ingest import ingest_restaurant_data
from etl.clean import clean_restaurant_data
from etl.transform import transform_restaurant_data
from etl.load import load_to_db
from database.setup_db import init_db

def run_pipeline():
    print("Initializing DB...")
    init_db()

    print("Ingesting data...")
    df = ingest_restaurant_data()

    print("Cleaning data...")
    df = clean_restaurant_data(df)

    print("Transforming data...")
    df = transform_restaurant_data(df)

    print("Loading data into DB...")
    load_to_db(df)

    print("Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()
