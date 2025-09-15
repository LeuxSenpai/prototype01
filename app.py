import os

import sqlite3 
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required


# Configure application
app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Connect to DB
conn = sqlite3.connect("ballstorage.db")
conn.row_factory = sqlite3.Row  # makes rows behave like dicts (similar to cs50.SQL)
db = conn.cursor()


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    return render_template("/index.html")

@app.route("/player")
@login_required
def player():
    # Get the username
    user = db.execute("SELECT username FROM users WHERE id = ?", session["user_id"])
    username = user[0]["username"]

    # Get stats for this player
    stats = db.execute("SELECT goals, position FROM player_stats WHERE user_id = ?", session["user_id"])

    if stats:
        goals = stats[0]["goals"]
        position = stats[0]["position"]
    else:
        goals = 0
        position = "NONE"

    return render_template("player.html", username=username, goals=goals, position=position)

@app.route("/player/<username>")
def player_profile(username):
    # Fetch the player stats by joining on user_id
    player = db.execute("""
        SELECT users.username, player_stats.goals, player_stats.position
        FROM users
        JOIN player_stats ON users.id = player_stats.user_id
        WHERE users.username = ?
    """, username)

    if not player:
        return apology("Player not found", 404)

    return render_template(
        "profile.html",
        username=player[0]["username"],
        goals=player[0]["goals"],
        position=player[0]["position"]
    )




@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute(
            "SELECT * FROM users WHERE username = ?", request.form.get("username")
        )

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(
            rows[0]["hash"], request.form.get("password")
        ):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")

@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    if request.method == "POST":
        username = request.form.get("username")
        position = request.form.get("position")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        # Validate submission
        if not username:
            flash("Username is required.")
            return apology("Username is required.")
        elif not position:
            flash("Position is required.")
            return apology("Position is required.")
        elif not password:
            flash("Password is required.")
            return apology("Password is required.")
        elif password != confirmation:
            flash("Passwords do not match.")
            return apology("Passwords do not match.")

        try:
            # If username already exists:
            if db.execute("SELECT username FROM users WHERE username = ?", username):
                flash("The username already exists.")
                return apology("The username already exists.")

            # Hash password
            hash_pw = generate_password_hash(password)

            # Insert into users table
            db.execute("INSERT INTO users(username, hash) VALUES (?, ?)", username, hash_pw)

            # Get the new user_id
            user_id = db.execute("SELECT id FROM users WHERE username = ?", username)[0]["id"]

            # Insert into player_stats table
            db.execute(
                "INSERT INTO player_stats(user_id, goals, position) VALUES (?, ?, ?)",
                user_id, 0, position
            )

            # Log the user in automatically
            session["user_id"] = user_id

            flash("Registered successfully!")
            return redirect("/")

        except Exception as e:
            flash("Registration failed due to an unexpected error.")
            return apology(f"An error occurred: {e}")

    return render_template("register.html")

@app.route("/rank")
def rank():
    # Get all players and their goals, sorted in descending order
    players = db.execute(
        "SELECT users.username, player_stats.goals,player_stats.position FROM player_stats JOIN users ON player_stats.user_id = users.id ORDER BY player_stats.goals DESC"
    )

    return render_template("rank.html", players=players)







