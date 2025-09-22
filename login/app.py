from flask import Flask, redirect, render_template, request, session
from flask_session import Session

# Configure application
app = Flask(__name__)

# Configure session (enable sessions on the server) : 
# This setup allows the app to store user session data (like the "name" field used in the login system) 
# securely on the server rather than in browser cookies.
app.config["SESSION_PERMANENT"] = False # Sessions will expire when the browser closes
app.config["SESSION_TYPE"] = "filesystem" # Session data is stored in files on the server's filesystem instead of the default signed cookies. This is more secure for larger session data and doesn't expose session contents to the client.
Session(app) # Initializes the Flask-Session extension with the configured settings, enabling server-side session management for your Flask application.

@app.route("/")
def index():
    if not session.get("name"):
        return redirect("/login")
    
    return render_template("index.html") # , name=session.get("name"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session["name"] = request.form.get("name")
        return redirect("/")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session["name"] = None
    return redirect("/")