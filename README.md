# Route Analytics Pipeline

A simple data-engineering project that processes mock restaurant and location data through an ETL pipeline and exposes results through a FastAPI endpoint.

## Features
- ETL workflow: **ingest → clean → transform → load**
- Cleans noisy and inconsistent geolocation data
- Computes distance from the user's location
- Stores processed results in SQLite
- Exposes a `/restaurants` API endpoint for recommendations

## Tech Stack
- Python (Pandas, FastAPI)
- SQLite
- ETL modules
- Simple distance-based recommendation logic

## Run the pipeline
