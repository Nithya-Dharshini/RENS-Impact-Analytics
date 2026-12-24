# RENS Data Dashboard

## Table of Contents
- [Preview](#preview)
- [Overview](#overview)
- [Motivation and Goal](#motivation-and-goal)
- [Technical Aspects](#technical-aspects)
- [Installation](#installation)
- [Run](#run)
- [Deployment](#deployment)
- [Directory Tree](#directory-tree)
- [Bug / Feature Request](#bug--feature-request)
- [Technologies Used](#technologies-used)
- [License](#license)
- [Credits](#credits)

## Preview

**Dashboard**

![Dashboard with charts and public/private controls](docs/screenshots/dashboard.png)

**More charts**

![Bubble chart, Sankey diagram, heatmap and priority chart](docs/screenshots/charts.png)

| Login | Upload data |
|---|---|
| ![Login page](docs/screenshots/login.png) | ![Upload page](docs/screenshots/upload.png) |

*Screenshots are from the project version built for RENS. Running this repository uses made-up sample data, so figures and some styling differ.*

Only two original graphs are included in [`examples/`](examples/), as a sample of the output.

## Overview
A Flask web application that cleans RENS's activity and organisation spreadsheets using pandas and transforms them into interactive Plotly dashboards. Built to help staff explore activity and partnership records, the application supports file uploads and allows selected visualisations to be embedded on external websites. This repository contains synthetic sample data.

## Motivation and Goal
RENS records its activities and partner organisations in spreadsheets, making it difficult to identify trends, evaluate engagement and communicate its work effectively. The goal was to build a self-service dashboard that enables staff to explore their data, monitor engagement patterns and use visual insights to support discussions and presentations during team meetings. By making RENS's activities and reach more visible to stakeholders, the dashboard also helps demonstrate the organisation's impact and strengthen its case for securing further funding.

## Technical Aspects
1. **Upload:** a logged-in user uploads a CSV or Excel file (up to 1 MB) for activities or organisations.
2. **Validation:** the columns are checked against the expected set, with a clear error if any are missing or unexpected.
3. **Cleaning:** pandas trims whitespace, parses dates and numbers, standardises codes and removes empty or duplicate rows.
4. **Visualisation:** Plotly functions in `activities_visuals.py` and `org_visuals.py` build the charts (bar charts, heatmaps, bubble and Sankey diagrams) and save each as an HTML page.
5. **Storage:** SQLite, through SQLAlchemy, records each graph and whether it is public.
6. **Access control:** Flask-Login protects the dashboard and private graphs, and Flask-WTF adds CSRF protection to the forms.
7. **Embedding:** public graphs can be placed on other sites with an iframe.

## Installation
You need Python 3.11 or newer (tested on 3.12). From the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
These steps are the same on Linux and macOS.

1. Create a password hash (you will be prompted for the password):

```bash
python -c "from getpass import getpass; from werkzeug.security import generate_password_hash as h; print(h(getpass(), method='pbkdf2:sha256'))"
```

2. Add the variables to `~/.bashrc` (Linux) or `~/.zshrc` (macOS), then reload the file with `source`:

```bash
export SECRET_KEY="long-random-string"
export ADMIN_USERNAME="admin"
export PASSWORD_HASH='paste-the-hash-here'   # keep the single quotes
```

3. Start the app:

```bash
source .venv/bin/activate
python main.py
```

Open http://127.0.0.1:5000 and log in. The database and graphs are created on first run.

## Deployment
The app includes `passenger_wsgi.py` for hosts that use Phusion Passenger, such as cPanel.

1. Upload the project and create a Python 3.11 application pointing to its folder.
2. Set `passenger_wsgi.py` as the startup file.
3. Install `requirements.txt` and set the three environment variables above.
4. On the server, initialise the database once: `python -c "from main import init_db; init_db()"`
5. Restart the application.

## Directory Tree
```
├── app
│   ├── __init__.py             # app factory and CLI commands
│   ├── routes.py               # login, dashboard, upload
│   ├── graphs/                 # graph pages and public/private toggle
│   ├── activities_visuals.py
│   ├── org_visuals.py
│   ├── data_validation.py
│   ├── data_cleaning.py
│   ├── db_init.py              # builds and regenerates graphs
│   ├── models.py, forms.py, users.py, errors.py
│   ├── datasets
│   │   ├── raw/
│   │   └── processed/
│   ├── static/                 # CSS
│   └── templates/              # pages (graphs are generated here)
├── docs/screenshots/
├── examples/                   # two example graphs
├── migrations/
├── config.py
├── main.py
├── passenger_wsgi.py
├── requirements.txt
├── .env.example
├── LICENSE
└── README.md
```

## Bug / Feature Request
Open an issue on this repository. Describe what you did, what you expected and what happened.

## Technologies Used
Python, Flask, Flask-Login, Flask-SQLAlchemy, Flask-Migrate, Flask-WTF, pandas, Plotly, SQLite, HTML, CSS, JavaScript.

## License
All rights reserved. **No one is allowed to use the original graphs or screenshots.

## Credits
- **Dataset:** the included data is made up. The original project used records provided by RENS.
- **Project partners:** RENS and 180DC Bristol.
