# Import libraries and dependencies
import os

from flask import Flask, render_template, redirect, flash, request
from dotenv import load_dotenv
from mysql.connector import Error

# Library and model for this project
from library import StayRepository, Database
from library.models import Stay

# Load environment variables and create the Flask application.
load_dotenv()
app = Flask(__name__)

# Allow urls to end without \slash
app.url_map.strict_slashes = False

# Allow Flask built-in flash messanger to send messages through redirects
app.secret_key = os.getenv("SECRET_KEY", "dev")

# Configure the database connection
DATABASE_CONFIG: dict = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", ""),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", ""),
}

# Create a StayRepository class object to be used in the app route functions below
stay_repository = StayRepository(Database(DATABASE_CONFIG))


# Get route to the index page of the web server
@app.get("/")
def index():
    return render_template("base.html")


# Get route to the about page of the project
@app.route("/about")
def about():
    return render_template("about.html")


# Get route to the feedback page of the web server
@app.get("/feedback")
def feedback():
    return render_template("feedback.html")


# Get route to the stay overview page of the web server
@app.get("/stays")
def stays():
    stays = stay_repository.get_stays()
    return render_template("stays.html", stays=stays)


# Get renders the stay form page while POST takes in the stay form variables to insert a new stay into the stays table of the database
@app.route("/stays/add", methods=["GET", "POST"])
def add_stay():
    if request.method == "GET":
        pets = stay_repository.get_pets()
        rooms = stay_repository.get_rooms()

        return render_template("stay_form.html", pets=pets, rooms=rooms, stay=None)

    form = request.form
    pet_id = form.get("pet_id", "").strip()
    room_id = form.get("room_id", "").strip()
    check_in = form.get("check_in", "").strip()
    check_out = form.get("check_out", "").strip()

    if not pet_id or not room_id or not check_in or not check_out:
        flash("Alle felt må fylles ut!")
        return redirect("/feedback", 303)

    try:
        new_stay = Stay(pet_id, room_id, check_in, check_out)
    except ValueError as e:
        # ref line 14: Allow message to confirm the stay was succesfully deleted when redirected to /feedback page
        flash(f"Noe gikk galt: {e}")
        return redirect("/feedback", 303)

    if stay_repository.room_check(new_stay.room_id, new_stay.check_in, new_stay.check_out):
        try:
            stay_repository.add_stay(new_stay)
            return redirect("/stays", code=303)
        except Error:
            app.logger.exception("Database query failed")
            return "Database unavailable", 503
    else:
        flash("Beklager, rommet er opptatt i tidsrommet. Prøv igjen.")
        return redirect("/feedback", 303)


# Get renders the stay form page while POST takes in the stay form variables to edit a existing stay in the stays table of the database
@app.route("/stays/edit/<int:stay_id>", methods=["GET", "POST"])
def edit_stay(stay_id: int):

    stay = stay_repository.get_stay(stay_id)

    if request.method == "GET":
        if stay == None:
            return "Stay not found", 404
        else:
            pets = stay_repository.get_pets()
            rooms = stay_repository.get_rooms()

            return render_template("stay_form.html", pets=pets, rooms=rooms, stay=stay)

    form = request.form
    pet_id = form.get("pet_id", "").strip()
    room_id = form.get("room_id", "").strip()
    check_in = form.get("check_in", "").strip()
    check_out = form.get("check_out", "").strip()

    if not pet_id or not room_id or not check_in or not check_out:
        flash("Alle felt må fylles ut!")
        return redirect("/feedback", 303)

    try:
        updated_stay = Stay(pet_id, room_id, check_in, check_out)
    except ValueError as e:
        # ref line 14: Allow message to confirm the stay was successfully deleted when redirected to /feedback page
        flash(f"Noe gikk galt: {e}")
        return redirect("/feedback", 303)

    if stay_repository.room_check(updated_stay.room_id, updated_stay.check_in, updated_stay.check_out, stay_id):
        try:
            stay_repository.update_stay(stay_id, updated_stay)
            return redirect("/stays", code=303)
        except Error:
            app.logger.exception("Database query failed")
            return "Database unavailable", 503
    else:
        flash("Beklager, rommet er opptatt i tidsrommet. Prøv igjen.")
        return redirect("/feedback", 303)


# POST only. Deletes a stay from the stay table with corresping stay_id passed into the function.
@app.post("/delete/<int:stay_id>")
def remove_stay(stay_id: int):
    try:
        stay_repository.delete_stay(stay_id)

        # ref line 14: Allow message to confirm the stay was successfully deleted when redirected to /feedback page
        flash("Slettingen var vellykket.")
        return redirect("/feedback", code=303)
    except Error:
        app.logger.exception("Database query failed")
        return "Database unavailable", 503


# Run the app. debug refers to the .env variable with matching name, host allows the app to be ran both locally and from a container. Port is standard Flask port.
if __name__ == "__main__":
    app.run(
        debug=os.getenv("FLASK_DEBUG", "").lower() == "true",
        host="0.0.0.0",
        port=5000
    )