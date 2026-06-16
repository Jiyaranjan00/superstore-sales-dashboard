# 📊 Superstore Sales Dashboard

> **A beginner data analytics project** — end-to-end pipeline from raw data → SQL analysis → interactive executive dashboard.  
> Built with Python, Pandas, SQLite, and Chart.js.

![Dashboard Preview](assets/preview.png)

## 🎯 Project Overview

An end-to-end data analytics project answering five real business questions using a synthetic Superstore Sales dataset (9,994 rows, 2020–2023):

| # | Business Question | Answered With |
|---|---|---|
| 1 | What are total sales and profit? | KPI cards |
| 2 | Which products sell the best? | Bar chart + table |
| 3 | Which regions perform best? | Grouped bar chart |
| 4 | What is the monthly sales trend? | Line chart |
| 5 | How do categories break down? | Donut chart |

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3** | Data generation, cleaning, pipeline |
| **Pandas** | Data manipulation, datetime parsing, derived columns |
| **SQLite** | In-memory relational database for SQL analysis |
| **SQL** | `GROUP BY`, `ORDER BY`, `CTEs`, `Window Functions` (LAG) |
| **Chart.js** | Interactive charts in the dashboard |
| **HTML/CSS** | One-page executive dashboard |

## 📁 Project Structure

```
superstore-sales-dashboard/
├── 01_data_cleaning.py       ← Data generation + Pandas cleaning
├── 02_sql_analysis.py        ← SQLite + SQL business queries
├── data/
│   ├── raw/
│   │   └── superstore_raw.csv
│   └── processed/
│       ├── superstore_clean.csv
│       ├── dashboard_data.json
│       ├── kpi.csv
│       ├── top_products.csv
│       ├── regions.csv
│       ├── monthly.csv
│       ├── categories.csv
│       ├── yoy.csv
│       └── states.csv
├── dashboard/
│   └── index.html            ← One-page interactive dashboard
├── requirements.txt
└── README.md
```

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/superstore-sales-dashboard.git
cd superstore-sales-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the pipeline
```bash
# Step 1: Generate and clean data
python 01_data_cleaning.py

# Step 2: Run SQL analysis
python 02_sql_analysis.py
```

### 4. View the dashboard
Open `dashboard/index.html` in any browser — no server needed.

## 📊 Key Findings

- **Total Revenue**: $36.5M across 9,981 orders (2020–2023)
- **Profit Margin**: 15.85% overall; Technology leads at ~22%
- **Top Region**: East ($9.36M) and Central ($9.23M) nearly tied
- **Best Category**: Technology dominates sales AND profit margin
- **Furniture Warning**: Low margin (~7%) — pricing strategy opportunity
- **Trend**: Sales dipped in 2021–2022 and recovered +1.35% in 2023

## 📚 What I Learned

- **Data Cleaning**: dtype conversion, derived columns, validation assertions
- **SQL**: Aggregations, JOINs, CTEs, Window Functions (`LAG` for YoY)
- **KPIs**: Sales, Profit, Margin, AOV — and when each matters
- **Dashboard Design**: Filters/slicers, chart selection by data type
- **Python → SQL → Visualization** end-to-end pipeline

## 🔗 Connect

**Jiya Ranjan** · B.Tech CSE (AI/ML) · GEC Jamui  
[LinkedIn](https://linkedin.com/in/jiyaranjan070904)
