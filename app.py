from flask import Flask, render_template, request, redirect, session
import sqlite3

from model import extract_details
from generator import generate_itinerary

import urllib.parse

app = Flask(__name__)
app.secret_key = "secret123"

#-------MAP ROUTE GENERATION-------#
def generate_map_route(city, activities):
    city = city.lower()

    base = "https://www.google.com/maps/dir/"

    # Add city + all activities as stops
    stops = [city] + activities

    route = "/".join([urllib.parse.quote(s) for s in stops])

    return base + route

#-------SMART ITINERARY GENERATION-------#
def smart_itinerary(city, days):

    data = {
        "mumbai": [
            "Gateway of India + Taj Hotel view",
            "Marine Drive sunset walk",
            "Juhu Beach street food",
            "Elephanta Caves ferry trip",
            "Colaba Causeway shopping",
            "Siddhivinayak Temple visit",
            "Bandra Worli Sea Link drive"
        ],
        "goa": [
            "Baga Beach relaxation",
            "Calangute water sports",
            "Anjuna flea market",
            "Dudhsagar Waterfalls trip",
            "Old Goa churches tour",
            "Cruise party in Mandovi River",
            "Fort Aguada sunset"
        ],
        "delhi": [
            "Red Fort + Chandni Chowk",
            "India Gate night visit",
            "Qutub Minar exploration",
            "Lotus Temple peace visit",
            "Humayun Tomb heritage walk",
            "Connaught Place shopping",
            "Akshardham temple show"
        ],
        "manali": [
        "Solang Valley adventure sports (paragliding, skiing)",
        "Rohtang Pass snow view trip",
        "Hadimba Devi Temple visit",
        "Mall Road shopping & café hopping",
        "Old Manali riverside cafes",
        "Jogini Waterfalls trek",
        "Vashisht hot water springs"
    ]
    }

    city = city.lower()
    places = data.get(city, data["mumbai"])  # default Mumbai

    itinerary = []
    idx = 0

    for i in range(days):
        day_plan = {
            "day": i + 1,
            "activities": []
        }

        # 3 activities per day (AI grouping logic)
        for _ in range(3):
            day_plan["activities"].append(places[idx % len(places)])
            idx += 1

        itinerary.append(day_plan)

    return itinerary


# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect("users.db")
    conn.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        email TEXT,
        password TEXT
    )
    """)
    conn.close()

init_db()

# ---------- LOGIN ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        user = conn.execute("SELECT * FROM users WHERE email=? AND password=?",
                            (email, password)).fetchone()
        conn.close()

        if user:
            session["user"] = user[1]
            return redirect("/home")
        else:
            return "Invalid Credentials"

    return render_template("login.html")


# ---------- SIGNUP ----------
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        
        existing = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        if existing:
            conn.close()
            return "Email already registered"
        
        conn.execute("INSERT INTO users(username,email,password) VALUES(?,?,?)",
                     (username, email, password))
        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("signup.html")


# ---------- HOME ----------
@app.route("/home", methods=["GET", "POST"])
def home():
    if request.method == "POST":

        from_place = request.form["from_place"]
        to_place = request.form["to_place"]
        days = int(request.form["days"])

        itinerary = smart_itinerary(to_place, days)

        print("ITINERARY DEBUG:")
        print(itinerary)

        for day in itinerary:
            day["map_link"] = generate_map_route(to_place, day["activities"])

        return render_template(
            "result.html",
            itinerary=itinerary,
            from_place=from_place,
            to_place=to_place,
            days=days
        )

    return render_template("home.html")
 
#---------- CHATBOT ----------#
@app.route("/chat", methods=["GET", "POST"])
def chat():
    # require login
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        user_input = request.form.get("message")

        if not user_input:
            return render_template("chat.html")

        try:
            location, days, interests = extract_details(user_input)

            # fallback safety
            if not location:
                location = "mumbai"
            if not days:
                days = 3

            itinerary = generate_itinerary(location, days, interests)

        except Exception as e:
            print("ERROR:", e)
            itinerary = [{
                "day": 1,
                "activities": ["Error generating itinerary"]
            }]
            days = 1

        for day in itinerary:
            day["map_link"] = generate_map_route(location, day["activities"]) 

        # save history
        if "history" not in session:
            session["history"] = []
        session["history"].append({
            "user": user_input,
            "bot": itinerary
        })
        session.modified = True

        return render_template("chat.html",
                               user_input=user_input,
                               itinerary=itinerary,
                               days=days)

    return render_template("chat.html")
# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

@app.route("/check")
def check():
    return "<h1>Working</h1>"



if __name__ == "__main__":
  app.run(debug=True, port=5001)