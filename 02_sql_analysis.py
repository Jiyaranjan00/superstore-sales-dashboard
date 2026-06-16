"""
=============================================================
 STEP 2 — SQL Analysis
 Superstore Sales Dashboard | Jiya Ranjan
=============================================================
 What this script teaches:
   - Loading CSV data into SQLite (a real SQL database)
   - Writing analytical SQL queries
   - GROUP BY, ORDER BY, HAVING, CTEs, Window Functions
   - Answering real business questions with SQL
   - Saving results as DataFrames for visualization
=============================================================
"""

import pandas as pd
import sqlite3
import json
import os

# ── Load cleaned data ────────────────────────────────────
df = pd.read_csv("data/processed/superstore_clean.csv", parse_dates=["Order Date", "Ship Date"])

# ── Create in-memory SQLite database ─────────────────────
# SQLite is a file-based SQL database — perfect for local analytics projects
conn = sqlite3.connect(":memory:")   # ← lives in RAM; fast for analysis
df.to_sql("sales", conn, index=False, if_exists="replace")
print("✅  Loaded 9,994 rows into SQLite table: sales\n")

def query(sql, label=""):
    """Helper: run SQL and return a DataFrame."""
    result = pd.read_sql_query(sql, conn)
    if label:
        print(f"{'─'*55}")
        print(f"  {label}")
        print(f"{'─'*55}")
        print(result.to_string(index=False))
        print()
    return result


# ════════════════════════════════════════════════════════
#  Q1. TOTAL SALES & PROFIT (KPI cards)
# ════════════════════════════════════════════════════════
kpi_df = query("""
    SELECT
        ROUND(SUM(Sales), 2)                          AS total_sales,
        ROUND(SUM(Profit), 2)                         AS total_profit,
        ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)   AS profit_margin_pct,
        COUNT(DISTINCT "Order ID")                    AS total_orders,
        ROUND(AVG(Sales), 2)                          AS avg_order_value,
        SUM(Quantity)                                 AS total_units_sold
    FROM sales
""", "Q1 — KPI Summary (Total Sales, Profit, Orders)")


# ════════════════════════════════════════════════════════
#  Q2. BEST-SELLING PRODUCTS (Top 10 by Sales)
# ════════════════════════════════════════════════════════
top_products_df = query("""
    SELECT
        "Product Name",
        Category,
        "Sub-Category",
        ROUND(SUM(Sales), 2)   AS total_sales,
        ROUND(SUM(Profit), 2)  AS total_profit,
        SUM(Quantity)          AS units_sold,
        ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS margin_pct
    FROM sales
    GROUP BY "Product Name", Category, "Sub-Category"
    ORDER BY total_sales DESC
    LIMIT 10
""", "Q2 — Top 10 Best-Selling Products by Revenue")


# ════════════════════════════════════════════════════════
#  Q3. TOP-PERFORMING REGIONS
# ════════════════════════════════════════════════════════
region_df = query("""
    SELECT
        Region,
        ROUND(SUM(Sales), 2)                          AS total_sales,
        ROUND(SUM(Profit), 2)                         AS total_profit,
        ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)   AS profit_margin_pct,
        COUNT(DISTINCT "Order ID")                    AS num_orders,
        ROUND(AVG(Sales), 2)                          AS avg_order_value
    FROM sales
    GROUP BY Region
    ORDER BY total_sales DESC
""", "Q3 — Top Regions by Sales")


# ════════════════════════════════════════════════════════
#  Q4. MONTHLY SALES TREND (Line chart data)
# ════════════════════════════════════════════════════════
monthly_df = query("""
    SELECT
        YearMonth,
        Year,
        Month,
        "Month Name",
        ROUND(SUM(Sales), 2)   AS monthly_sales,
        ROUND(SUM(Profit), 2)  AS monthly_profit,
        COUNT(DISTINCT "Order ID") AS num_orders
    FROM sales
    GROUP BY YearMonth, Year, Month, "Month Name"
    ORDER BY Year, Month
""", "Q4 — Monthly Sales Trend (first 6 rows shown)")


# ════════════════════════════════════════════════════════
#  Q5. CATEGORY BREAKDOWN
# ════════════════════════════════════════════════════════
category_df = query("""
    SELECT
        Category,
        "Sub-Category",
        ROUND(SUM(Sales), 2)                          AS total_sales,
        ROUND(SUM(Profit), 2)                         AS total_profit,
        ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2)   AS profit_margin_pct,
        SUM(Quantity)                                 AS units_sold
    FROM sales
    GROUP BY Category, "Sub-Category"
    ORDER BY Category, total_sales DESC
""", "Q5 — Category & Sub-Category Breakdown")


# ════════════════════════════════════════════════════════
#  BONUS: Year-over-Year Growth (Window Function)
# ════════════════════════════════════════════════════════
yoy_df = query("""
    WITH yearly AS (
        SELECT
            Year,
            ROUND(SUM(Sales), 2)  AS annual_sales,
            ROUND(SUM(Profit), 2) AS annual_profit
        FROM sales
        GROUP BY Year
    )
    SELECT
        Year,
        annual_sales,
        annual_profit,
        LAG(annual_sales) OVER (ORDER BY Year) AS prev_year_sales,
        ROUND(
            (annual_sales - LAG(annual_sales) OVER (ORDER BY Year))
            * 100.0 / LAG(annual_sales) OVER (ORDER BY Year),
            2
        ) AS yoy_growth_pct
    FROM yearly
    ORDER BY Year
""", "BONUS — Year-over-Year Sales Growth")


# ════════════════════════════════════════════════════════
#  BONUS: State-level Sales (for Map visualization)
# ════════════════════════════════════════════════════════
state_df = query("""
    SELECT
        State,
        Region,
        ROUND(SUM(Sales), 2)   AS total_sales,
        ROUND(SUM(Profit), 2)  AS total_profit,
        COUNT(DISTINCT "Order ID") AS num_orders
    FROM sales
    GROUP BY State, Region
    ORDER BY total_sales DESC
""", "MAP DATA — Sales by State")


# ── Save all query results ────────────────────────────────
results = {
    "kpi":           kpi_df,
    "top_products":  top_products_df,
    "regions":       region_df,
    "monthly":       monthly_df,
    "categories":    category_df,
    "yoy":           yoy_df,
    "states":        state_df,
}

os.makedirs("data/processed", exist_ok=True)
for name, frame in results.items():
    path = f"data/processed/{name}.csv"
    frame.to_csv(path, index=False)

# Also save as JSON for the dashboard
dashboard_data = {}
for name, frame in results.items():
    dashboard_data[name] = frame.to_dict(orient="records")

with open("data/processed/dashboard_data.json", "w") as f:
    json.dump(dashboard_data, f, indent=2, default=str)

print("=" * 55)
print("✅  All SQL results saved to data/processed/")
print("✅  dashboard_data.json created for the dashboard")
print("=" * 55)
conn.close()
