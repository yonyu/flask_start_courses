from cs50 import SQL
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

#REGISTRANTS = {}

db = SQL("sqlite:///froshims.db")

SPORTS = [
    "Basketball",
    "Soccer",
    "Ultimate Frisbee"
]


@app.route('/')
def index():
    return render_template('index.html', sports=SPORTS)


@app.route('/deregister', methods=["POST"])
def deregister():

    # Forget registrant
    id = request.form.get("id")
    if id:
        db.execute("DELETE FROM registrants WHERE id = ?", id)
    return redirect("/registrants")


@app.route('/register', methods=['POST'])
def register():
    # Validate submission
    name = request.form.get("name")
    sport = request.form.get("sport")
    if not name or sport not in SPORTS:
        return render_template("failure.html")

    # Remember registrant
    #REGISTRANTS[name] = sport
    db.execute("INSERT INTO registrants (name, sport) VALUES (?, ?)", name, sport)

    #confirm registration
    return redirect('/registrants')


@app.route('/registrants')
def registrants():
    registrants = db.execute("SELECT * FROM registrants")
    return render_template("registrants.html", registrants=registrants)
