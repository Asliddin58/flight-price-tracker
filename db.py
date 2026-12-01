import os
import psycopg
from dotenv import load_dotenv
from datetime import datetime 

load_dotenv() #reads .env file

def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )

def main():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT r.origin, r.destination, pc.airline, pc.price
            FROM price_checks pc
            JOIN routes r ON pc.route_id = r.id
            ORDER BY pc.price;
        """).fetchall()
    for origin, destination, airline, price in rows:
        print(f"{origin} -> {destination} | {airline} | ${price}")


def add_price_check(route_id, airline, price, departure_time, duration_minutes, checked_at=None):
    if checked_at is None:
        checked_at = datetime.now()
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO price_checks (route_id, airline, price, departure_time, duration_minutes, checked_at)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (route_id, airline, price, departure_time, duration_minutes, checked_at),        
        )

def get_routes():
    with get_connection() as conn:
        rows = conn.execute("SELECT id, origin, destination, departure_date FROM routes;").fetchall()
    return rows


def get_price_trend():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT DATE(checked_at) AS day, MIN(price) AS cheapest
            FROM price_checks
            GROUP BY DATE(checked_at)
            ORDER BY day;
        """).fetchall()
    return rows


if __name__ == "__main__":
    main()
        