"""
Formula 1 Race Intelligence - Flask web app
-------------------------------------------
Serves the website that contains the embedded Tableau Public Dashboard and Story.

Run:   python app.py
Open:  http://127.0.0.1:5000
"""

from flask import Flask, redirect, render_template

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Edit these details for the Contact section of the website
# ---------------------------------------------------------------------------
SITE = {
    "title": "Formula 1 Race Intelligence",
    "author": "Anurag Anand Roy",
    "college": "Medicaps University",
    "email": "2600103@medicaps.ac.in",
}

# ---------------------------------------------------------------------------
# Numbers below were calculated from F1_Racing_Project_Dataset.xlsx
# ---------------------------------------------------------------------------
KPIS = [
    ("10", "Competing Teams"),
    ("17", "Seasons in Play (2010-2026)"),
    ("6,464", "Race Outcomes Logged"),
    ("29", "Circuits Showcased"),
]

DRIVERS = [  # driver, points, podiums, dnfs
    ("Max Verstappen", 4640, 187, 17),
    ("Lewis Hamilton", 4491, 174, 12),
    ("Sergio Perez", 3366, 97, 29),
    ("George Russell", 3299, 115, 17),
    ("Charles Leclerc", 3243, 113, 28),
    ("Carlos Sainz", 3147, 63, 34),
    ("Lando Norris", 2454, 85, 16),
    ("Oscar Piastri", 1816, 35, 24),
    ("Esteban Ocon", 1136, 25, 21),
    ("Pierre Gasly", 811, 7, 18),
]

TEAMS = [  # team, race points, championship points, podiums
    ("Red Bull Racing", 8006, 8006, 284),
    ("Mercedes", 7790, 7790, 289),
    ("Ferrari", 5778, 6390, 176),
    ("McLaren", 4270, 4270, 120),
    ("Alpine", 1947, 1947, 32),
]

INSIGHTS = [
    ("Red Bull Racing leads the points table",
     "Red Bull Racing collected 8,006 points, followed by Mercedes with 7,790 and Ferrari with 6,390 in the championship standings."),
    ("Verstappen tops the driver leaderboard",
     "Max Verstappen scored 4,640 points, just ahead of Lewis Hamilton with 4,491. He also leads the podium count with 187."),
    ("Reliability: Sainz has the most DNFs",
     "Of the 396 retirements in the dataset, Carlos Sainz has the most (34), followed by Sergio Perez (29) and Charles Leclerc (28)."),
    ("Tyre strategy is evenly balanced",
     "Soft (31.52%), Medium (30.78%) and Hard (30.36%) tyres are used almost equally, while Intermediates make up only 7.34%."),
    ("Bahrain appears most often",
     "Bahrain has the most race results logged (2,168), ahead of the USA (400) and Brazil, Canada and UAE (308 each)."),
    ("Mercedes leads the podium table",
     "Mercedes has 289 podiums, with Red Bull Racing close behind on 284 and Ferrari on 176."),
]

SCENES = [  # the 9 scenes of the Tableau story
    ("Global Scale Overview", "KPI summary of teams, seasons, results and circuits"),
    ("Global Driver Distribution", "Where Grand Prix drivers race around the world"),
    ("Driver Reliability Analysis", "DNF counts by driver and reason"),
    ("Driver Performance Leaderboard", "Top drivers by points"),
    ("Team Performance Ranking", "Team points from race results"),
    ("Team Championship Analysis", "Championship points by team"),
    ("Tyre Compound Usage", "Soft, Medium, Hard and Intermediate usage"),
    ("Country-wise Race Participation", "Race results logged per country"),
    ("Podium Achievements", "Podiums by driver and team"),
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        site=SITE,
        kpis=KPIS,
        drivers=DRIVERS,
        teams=TEAMS,
        insights=INSIGHTS,
        scenes=SCENES,
    )


# Short links that jump to a section of the single-page website
@app.route("/dashboard")
def dashboard():
    return redirect("/#dashboard")


@app.route("/story")
def story():
    return redirect("/#story")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html", site=SITE), 404


if __name__ == "__main__":
    app.run(debug=True)
