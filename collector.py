import random 
from datetime import datetime, time

from db import get_routes, add_price_check

AIRLINES = ["UzbekAirways", "Turkish Airlines", "Aeroflot", "Lufthansa", "Qatar Airways", "Emirates", "Etihad Airways"]

def fake_price_check(departure_date):
    airline = random.choice(AIRLINES)
    price = round(random.uniform(550, 1100), 2)
    h = random.randint(0, 23)
    m = random.randrange(0, 60, 5)
    duration_minutes = random.randrange(600, 900, 30)
    departure_time = datetime.combine(departure_date, time(h, m))

    return airline, price, departure_time, duration_minutes


def collect():
    routes = get_routes()
    for route_id, origin, destination, departure_date in routes:
        for _ in range(3):
            airline, price, departure_time, duration_minutes = fake_price_check(departure_date)
            add_price_check(route_id, airline, price, departure_time, duration_minutes)
        print(f"Saved 3 prices for {origin} -> {destination}")


if __name__ == "__main__":
    collect()