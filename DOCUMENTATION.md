# Formula 1 Race Intelligence: Project Documentation

## 1. Introduction

This project analyses Formula 1 race data from 2010 to 2026 using Tableau Public and presents the results on a Flask website. It covers 17 seasons, 10 teams, 19 drivers, 29 circuits and 6,464 race results. The aim is to let fans, analysts and strategists explore driver performance, team strength, reliability, tyre usage and race participation in one interactive place.

## 2. Dataset

The dataset (`F1_Racing_Project_Dataset.xlsx`) has 5 sheets and 13,748 rows in total:

| Sheet | Rows | Purpose |
|---|---|---|
| race_results | 6,464 | Main table: one row per driver per race |
| circuits | 29 | Circuit details such as country, length and type |
| championship_standings | 311 | Season points, wins and podiums per driver and team |
| lap_intelligence | 3,814 | Lap times, sector times and tyre compound |
| qualifying_results | 3,130 | Qualifying results |

## 3. Data Preparation

Preparation was done in Tableau's data source tab.

- **Null and missing values:** retired cars have no finish position, positions gained or gap to leader. These fields were wrapped in `IFNULL(..., 0)` and the rows were kept, so reliability could still be analysed.
- **Aliasing:** the empty `Dnf Reason` was renamed to "Finished".
- **Data types:** `Race Date` was set to Date, numeric fields kept as continuous measures, text fields kept as discrete dimensions, and `Country` given a geographic role.
- **Relationships:** the sheets were linked in Tableau's data model with race_results as the main table (circuits on circuit ID; the other tables on matching keys).
- **Calculated fields:** `DNF Count` = `SUM([Dnf])`; `Top N Filter` = `RANK(SUM([Points])) <= [Top N Parameter]`; and four KPI fields (`Competing Teams`, `Seasons in Play`, `Race Outcomes Logged`, `Circuits Showcased`).
- **Parameter:** `Top N Parameter` (default 10) decides how many drivers appear on the leaderboard.
- **Filters:** `Dnf Reason` and `Year of Race Date` were added as dashboard-level controls.

## 4. Data Visualization

Nine unique visualizations were built, each on its own worksheet:

1. **KPI cards:** 10 teams, 17 seasons, 6,464 race results and 29 circuits.
2. **Global Driver Distribution:** a filled map showing race records per country.
3. **Driver Reliability Analysis:** a stacked bar of DNFs per driver, split by reason.
4. **Driver Performance Leaderboard:** a bar chart of points per driver, limited by Top N.
5. **Team Performance Ranking:** a horizontal bar chart of team points.
6. **Team Championship Performance Analysis:** a bar chart of championship points per team.
7. **Tyre Compound Usage Distribution:** a pie chart of laps by tyre compound.
8. **Country-wise Race Participation:** a treemap of race results by country.
9. **Podium Achievements by Driver and Team:** packed bubbles sized by podiums.

## 5. Dashboard

The worksheets were assembled into one dashboard called "Formula 1 Race Intelligence Dashboard" (fixed size 1500 x 850). It uses a black background with red and white accents. The layout has a title banner, a second row with the four KPI tiles and three controls (Dnf Reason, Year of Race Date, Top N Parameter), then the map with the reliability chart, the leaderboard with the team ranking, and a bottom row with the championship chart, tyre pie, country treemap and podium bubbles.

## 6. Data Story

A story of 9 scenes, titled "Formula 1 Race Intelligence: From Global Overview to Championship Success", walks through the data: global scale (KPIs), driver distribution, reliability, driver leaderboard, team ranking, team championship, tyre usage, country participation and podium achievements. Each scene shows one worksheet with a caption.

## 7. Web Integration

The dashboard and story were published to Tableau Public and embedded in a Flask website.

- `app.py` is the Flask application. It renders `templates/index.html`.
- `extract.py` reads the Tableau embed code or link from the `embeds` folder.
- `fix_tableau_embeds.py` builds a full-width, responsive embed.
- `update_html.py` inserts the embeds between marked comments in the page.
- The page has sections for Home, Project, Dashboard, Story, Gallery, Insights, Drivers and Contact, with a dark F1 theme.

To run it: `pip install -r requirements.txt`, then `python app.py`, then open http://127.0.0.1:5000. A copy of the same page (`index.html`) is also published through GitHub Pages.

## 8. Key Findings

- Red Bull Racing leads with 8,006 points, then Mercedes (7,790) and Ferrari (6,390 championship points).
- Max Verstappen has the most points (4,640) and podiums (187); Lewis Hamilton follows with 4,491 points and 174 podiums.
- There were 396 retirements. Carlos Sainz has the most (34). Engine, hydraulics and mechanical failures are the top causes.
- Soft (31.52%), Medium (30.78%) and Hard (30.36%) tyres are used almost equally; Intermediates account for 7.34%.
- Bahrain has the most race results logged (2,168). Mercedes has the most team podiums (289).

## 9. Publishing

The project is stored in a public GitHub repository with the dataset, website code, documentation and screenshots. The Tableau views are available on Tableau Public and the website can be opened live through GitHub Pages.

## 10. Tools Used

Tableau Public, Python 3, Flask, HTML, CSS, JavaScript, Excel, VS Code, GitHub.
