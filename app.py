from fastapi import FastAPI
from db import get_price_trend

app = FastAPI()

@app.get("/api/price-trend")
def price_trend():
    return [{"day": day, "cheapest": cheapest} for day, cheapest in get_price_trend()]