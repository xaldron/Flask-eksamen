# Import libraries and dependencies
import os

from flask import Flask, render_template, redirect
from dotenv import load_dotenv

from library import StayRepository, Database

# Load environment variables and create the Flask application.
load_dotenv()
app = Flask(__name__)

app.url_map.strict_slashes = False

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

@app.get("/stays")
def stays():
    stays = stay_repository.get_stays()
    return render_template("stays.html", stays=stays)

@app.post("/delete/<int:stay_id>")
def remove_stay(stay_id: int):
    stay_repository.delete_stay(stay_id)
    return redirect("/stays", code=303)


if __name__ == "__main__":
    app.run(debug=True)