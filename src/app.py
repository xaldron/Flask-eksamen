# Import libraries and dependencies
import os

from flask import Flask, render_template, redirect, flash, request
from dotenv import load_dotenv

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

stay_repository = StayRepository(Database(DATABASE_CONFIG))
@app.get("/")
def index():
    return render_template("base.html")

@app.get("/feedback")
def feedback():
    return render_template("feedback.html")

@app.get("/stays")
def stays():
    stays = stay_repository.get_stays()
    return render_template("stays.html", stays=stays)

@app.route("/stays/add", methods=["GET", "POST"])
def add_stay():
    if request.method == "GET":
        pets = stay_repository.get_pets()
        rooms = stay_repository.get_rooms()

        return render_template("stay_form.html", pets=pets, rooms=rooms, stay=None)

    form = request.form
    try:
        new_stay = Stay(
            form.get("pet_id"),
            form.get("room_id"),
            form.get("check_in"),
            form.get("check_out"),
        )
    except ValueError as e:
        # ref line 14: Allow message to confirm the stay was succesfully deleted when redirected to /feedback page
        flash(f"Noe gikk galt: {e}")
        return redirect("/feedback", 303)

    stay_repository.add_stay(new_stay)
    return redirect("/stays", code=303)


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
    try:
        updated_stay = Stay(
            form.get("pet_id"),
            form.get("room_id"),
            form.get("check_in"),
            form.get("check_out"),
        )
    except ValueError as e:
        # ref line 14: Allow message to confirm the stay was succesfully deleted when redirected to /feedback page
        flash(f"Noe gikk galt: {e}")
        return redirect("/feedback", 303)

    stay_repository.update_stay(stay_id, updated_stay)
    return redirect("/stays", code=303)




@app.post("/delete/<int:stay_id>")
def remove_stay(stay_id: int):
    stay_repository.delete_stay(stay_id)

    # ref line 14: Allow message to confirm the stay was succesfully deleted when redirected to /feedback page
    flash("Slettingen var vellykket.")
    return redirect("/feedback", code=303)


if __name__ == "__main__":
    app.run(debug=True)