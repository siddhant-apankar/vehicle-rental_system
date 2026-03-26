from flask import Flask, render_template, request, redirect
from rental_system import Vehicle

app = Flask(__name__)

# Sample data (acts like database)
vehicles = [
    {"name": "Swift", "price": 1500, "type": "car", "image": "pexels-negativespace-97075.jpg"},
    {"name": "Activa", "price": 300, "type": "scooter", "image": "pexels-yaroslav-shuraev-1553962.jpg"},
    {"name": "Royal Enfield", "price": 900, "type": "bike", "image": "pexels-introspectivedsgn-4695098.jpg"}
]

bookings = []

# HOME
@app.route("/")
def home():
    return render_template("Homepage.html")


# VEHICLES PAGE
@app.route("/vehicles")
def show_vehicles():
    return render_template("vehicles.html", vehicles=vehicles)


# DETAILS PAGE
@app.route("/details/<name>")
def details(name):
    vehicle = next((v for v in vehicles if v["name"] == name), None)
    return render_template("vehicle-details.html", vehicle=vehicle)


# BOOKING
@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    days = int(request.form["days"])

    vehicle = next((v for v in vehicles if v["name"] == name), None)

    total = vehicle["price"] * days

    bookings.append({
        "name": name,
        "days": days,
        "total": total
    })

    return redirect("/confirmation")


# CONFIRMATION
@app.route("/confirmation")
def confirmation():
    last_booking = bookings[-1] if bookings else None
    return render_template("confirmation.html", booking=last_booking)


if __name__ == "__main__":
    app.run(debug=True)