# Formula 1 Race Intelligence: From Global Overview to Championship Success

An interactive, dark-themed Formula 1 analytics dashboard and a 9-scene data story (2010-2026) built in Tableau Public and wrapped in a Flask web application.

## Live Links

| What | Link |
|---|---|
| Tableau Dashboard | [F1 Race Intelligence Dashboard](https://public.tableau.com/views/F1RACINGDashboard/F1Dashboard) |
| Tableau Story (9 scenes) | [From Global Overview to Championship Success](https://public.tableau.com/views/F1RACEStory_17982113178090/Story1) |
| Live Website (GitHub Pages) | https://anuraganandroy.github.io/F1-Race-Intelligence-Dashboard/ |
| Project Documentation (Google Doc) | PASTE-YOUR-GOOGLE-DOC-LINK-HERE |

## Preview

![Dashboard preview](visuals/dashboard_preview.png)

![Story preview](visuals/story_preview.png)

## Project Overview

- **Dataset:** 13,748 rows across 5 related tables, covering the 2010-2026 Formula 1 seasons.
- **Tools:** Tableau Public, Python, Flask, HTML, CSS and JavaScript.
- **Goal:** turn raw race data into one interactive view of driver performance, team strength, reliability, tyre usage and circuit participation.

### Key Numbers

| KPI | Value |
|---|---|
| Competing Teams | 10 |
| Seasons in Play | 17 |
| Race Outcomes Logged | 6,464 |
| Circuits Showcased | 29 |

## Dataset

File: `data/F1_Racing_Project_Dataset.xlsx`

| Sheet | Rows | Columns | What it holds |
|---|---|---|---|
| race_results | 6,464 | 42 | Main fact table: driver, team, grid and finish position, points, DNF flag and reason, weather, pit stops, tyre strategy |
| circuits | 29 | 9 | Circuit name, country, city, lap length, type, altitude and direction |
| championship_standings | 311 | 10 | Driver and team points per season, wins, podiums, pole positions, DNFs |
| lap_intelligence | 3,814 | 14 | Lap and sector times, speed trap, tyre compound and tyre age |
| qualifying_results | 3,130 | 16 | Qualifying session results and lap times |

## Data Preparation (Tableau)

- **Null handling:** retired cars have no finish position, so `Finish Position`, `Positions Gained` and `Gap To Leader S` were wrapped in `IFNULL(..., 0)`. DNF rows are kept so reliability can be analysed.
- **Aliasing:** the empty `Dnf Reason` (a completed race) was renamed to **Finished**.
- **Relationships:** the five sheets are linked in Tableau's data model (race_results is the main table).
- **Data types:** `Race Date` set to Date; numeric fields kept as measures, text fields as dimensions; `Country` given a geographic role.
- **Calculated fields:** `DNF Count`, `Top N Filter`, and the four KPI measures (`Competing Teams`, `Seasons in Play`, `Race Outcomes Logged`, `Circuits Showcased`).
- **Parameter:** `Top N Parameter` (default 10) controls how many drivers the leaderboard shows.

## The 9 Visualizations

| # | Visualization | Chart type | Main fields |
|---|---|---|---|
| 1 | KPI summary | Text cards | Measure Names / Measure Values |
| 2 | Global Driver Distribution Across Grand Prix Nations | Filled map | Country, record count |
| 3 | Driver Reliability Analysis | Stacked bar | Driver, DNF Count, Dnf Reason |
| 4 | Driver Performance Leaderboard | Bar chart | Driver, Points, Top N Filter |
| 5 | Team Performance Ranking | Horizontal bar | Team, Points |
| 6 | Team Championship Performance Analysis | Bar chart | Team, Points (championship_standings) |
| 7 | Tyre Compound Usage Distribution | Pie chart | Tyre Compound, % of laps |
| 8 | Country-wise Race Participation | Treemap | Country, record count |
| 9 | Podium Achievements by Driver and Team | Packed bubbles | Team, Driver, Podiums |

## Dashboard

- Title: **Formula 1 Race Intelligence Dashboard**, black background with red and white accents, fixed size 1500 x 850.
- Layout: title banner, row of 4 KPI tiles with 3 global controls (**Dnf Reason**, **Year of Race Date**, **Top N Parameter**), then the map and reliability chart, the leaderboard and team ranking, and a bottom row of championship, tyre, country and podium views.

## Data Story (9 Scenes)

1. Global scale overview (KPIs)
2. Global driver distribution
3. Driver reliability analysis (DNFs)
4. Driver performance leaderboard
5. Team performance ranking
6. Team championship analysis
7. Tyre compound usage
8. Country-wise race participation
9. Podium achievements by driver and team

## Key Insights

- **Red Bull Racing** leads with 8,006 points, followed by Mercedes (7,790) and Ferrari (6,390 in the championship standings).
- **Max Verstappen** has the most points (4,640), just ahead of Lewis Hamilton (4,491), and the most podiums (187).
- Of **396 retirements**, Carlos Sainz has the most (34). The most common causes are engine (73), hydraulics (70) and mechanical (67) failures.
- Tyre use is evenly split: Soft 31.52%, Medium 30.78%, Hard 30.36%, Intermediate 7.34%.
- **Bahrain** has the most race results logged (2,168), followed by the USA (400).
- **Mercedes** has the most team podiums (289), with Red Bull Racing on 284.

## Web Integration (Flask)

The Tableau Public dashboard and story are embedded in a single-page Flask website, so every filter and parameter stays interactive in the browser.

- `app.py` serves `templates/index.html`.
- Three helper scripts keep the embeds up to date:
  1. `extract.py` reads the Tableau embed code or link from `embeds/dashboard_embed.txt` and `embeds/story_embed.txt`.
  2. `fix_tableau_embeds.py` builds clean, full-width embed HTML.
  3. `update_html.py` inserts it into `templates/index.html`.

### Run locally

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

### Use your own Tableau views

Put your Tableau Public link or embed code in the two files inside `embeds/`, then run:

```bash
python extract.py
python fix_tableau_embeds.py
python update_html.py
```

### Optional pictures

Add `static/img/hero.jpg`, `static/img/car.png` and the nine gallery screenshots in `static/img/gallery/` (see the README files in those folders).

## Repository Structure

```
F1-Race-Intelligence-Dashboard/
├── README.md                      Project overview
├── DOCUMENTATION.md               Full project documentation
├── app.py                         Flask application
├── requirements.txt               Python dependencies
├── index.html                     Same website for GitHub Pages
├── templates/index.html           Website used by Flask
├── static/img/                    Hero image, car image and gallery screenshots
├── embeds/                        Tableau embed codes and generated embed HTML
├── extract.py                     Step 1: read embed codes
├── fix_tableau_embeds.py          Step 2: build responsive embeds
├── update_html.py                 Step 3: insert embeds into the page
├── data/F1_Racing_Project_Dataset.xlsx   5-sheet dataset
└── visuals/                       Dashboard and story screenshots
```

## Author

Anurag Anand Roy
