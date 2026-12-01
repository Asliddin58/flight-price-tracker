import random 
from datetime import datetime, time, timedelta

from db import get_routes, add_price_check

AIRLINES = ["UzbekAirways", "Turkish Airlines", "Aeroflot", "Lufthansa", "Qatar Airways", "Emirates", "Etihad Airways"]

def fake_price_check(departure_date, checked_at):
    days_left = (departure_date - checked_at.date()).days
    airline = random.choice(AIRLINES)
    price = round((550 + ((60 - days_left) * 6) + random.uniform(-60, 60)), 2)
    h = random.randint(0, 23)
    m = random.randrange(0, 60, 5)
    duration_minutes = random.randrange(600, 900, 30)
    departure_time = datetime.combine(departure_date, time(h, m))

    return airline, price, departure_time, duration_minutes


def collect():
    routes = get_routes()
    for route_id, origin, destination, departure_date in routes:
        for _ in range(3):
            checked_at = datetime.now()
            airline, price, departure_time, duration_minutes = fake_price_check(departure_date, checked_at)
            add_price_check(route_id, airline, price, departure_time, duration_minutes, checked_at)
        print(f"Saved 3 prices for {origin} -> {destination}")


def backfill(days=30):
    routes = get_routes()
    for route_id, origin, destination, departure_date in routes:
        for days_ago in range(days, 0, -1):
            checked_at = datetime.now() - timedelta(days=days_ago)
            for _ in range(3):
                airline, price, departure_time, duration_minutes = fake_price_check(departure_date, checked_at)
                add_price_check(route_id, airline, price, departure_time, duration_minutes, checked_at) 
        print(f"Backfilled {days} days for {origin} -> {destination}")

if __name__ == "__main__":
    backfill()