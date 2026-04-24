
from flask import Flask, abort, render_template, request

from services.car_service import (
    get_car_by_id,
    get_filter_choices,
    load_cars,
    search_cars,
)


app = Flask(__name__)


@app.route("/")
def index():
    cars = load_cars()
    filtered_cars, active_filters = search_cars(cars, request.args)

    return render_template(
        "index.html",
        cars=filtered_cars,
        filter_choices=get_filter_choices(cars),
        active_filters=active_filters,
        total_results=len(filtered_cars),
    )


@app.route("/cars/<int:car_id>")
def car_detail(car_id: int):
    car = get_car_by_id(load_cars(), car_id)
    if car is None:
        abort(404)

    return render_template("car_detail.html", car=car)


if __name__ == "__main__":
    app.run(debug=True)