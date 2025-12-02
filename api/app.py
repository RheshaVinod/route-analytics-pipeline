from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/restaurants")
def get_restaurants(limit: int = 5):
    conn = sqlite3.connect("restaurants.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, lat, lon, rating, distance
        FROM restaurants
        ORDER BY distance ASC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()
    conn.close()

    return {"results": rows}
