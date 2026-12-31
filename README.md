# Environmental Intelligence

Finds days with unusual temperatures in Indian cities and shows them on a web dashboard.

![Dashboard](docs/dashboard.png)

## Features
- Current weather and 10 years (2016–2025) of daily history for Delhi, Mumbai, Bengaluru, Chennai and Kolkata
- Validation that rejects missing or impossible current readings
- Seasonal temperature anomaly detection with low, medium and high severity
- REST API and React dashboard with a yearly timeline

## How it works
Open-Meteo → PostgreSQL → anomaly detection → FastAPI → React

Each day in 2025 is compared with days within 15 days of the same date in earlier years, using a robust z-score (median and median absolute deviation). A score of 3 or more in either direction is flagged.

## Tech stack
Python, FastAPI, SQLAlchemy, PostgreSQL (Neon), React, TypeScript, Vite, pytest

## Run locally
Needs Python 3.12, Node.js and a PostgreSQL database. Commands are for Windows PowerShell.

Copy `.env.example` to `.env` and set `DATABASE_URL`.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m app.ingestion.history
.\.venv\Scripts\python -m app.ml.save_anomalies
.\.venv\Scripts\python -m uvicorn app.main:app --reload
```

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

## Tests
Run `.\.venv\Scripts\python -m pytest` in `backend`.

## Limitations
- Temperature anomalies only, for 2025
- Uses modelled and reanalysis data, not weather station readings
- Severity means how rare a day is, not how dangerous
- Accuracy has not been formally evaluated

## Planned
Rainfall and wind anomalies, a map, Isolation Forest and AI explanations

## Data
Weather data by [Open-Meteo](https://open-meteo.com/) (CC BY 4.0)