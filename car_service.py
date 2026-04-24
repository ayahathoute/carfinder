
import json
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "cars.json"


def load_cars():
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def get_filter_choices(cars):
    return {
        "brands": sorted({car["brand"] for car in cars}),
        "models": sorted({car["model"] for car in cars}),
        "fuel_types": sorted({car["fuel_type"] for car in cars}),
        "transmissions": sorted({car["transmission"] for car in cars}),
    }


def get_car_by_id(cars, car_id):
    return next((car for car in cars if car["id"] == car_id), None)


def search_cars(cars, params):
    active_filters = {
        "max_price": params.get("max_price", "").strip(),
        "min_horsepower": params.get("min_horsepower", "").strip(),
        "max_horsepower": params.get("max_horsepower", "").strip(),
        "brand": params.get("brand", "").strip(),
        "model": params.get("model", "").strip(),
        "fuel_type": params.get("fuel_type", "").strip(),
        "transmission": params.get("transmission", "").strip(),
    }

    filtered_cars = [
        car for car in cars if _matches_filters(car, active_filters)
    ]
    return filtered_cars, active_filters


def _matches_filters(car, filters):
    max_price = _parse_int(filters["max_price"])
    min_horsepower = _parse_int(filters["min_horsepower"])
    max_horsepower = _parse_int(filters["max_horsepower"])

    if max_price is not None and car["price"] > max_price:
        return False

    if min_horsepower is not None and car["horsepower"] < min_horsepower:
        return False

    if max_horsepower is not None and car["horsepower"] > max_horsepower:
        return False

    if filters["brand"] and car["brand"] != filters["brand"]:
        return False

    if filters["model"] and car["model"] != filters["model"]:
        return False

    if filters["fuel_type"] and car["fuel_type"] != filters["fuel_type"]:
        return False

    if filters["transmission"] and car["transmission"] != filters["transmission"]:
        return False

    return True


def _parse_int(value):
    try:
        return int(value) if value else None
    except ValueError:
        return None