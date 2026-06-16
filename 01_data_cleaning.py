"""
=============================================================
 STEP 1 — Data Generation & Cleaning
 Superstore Sales Dashboard | Jiya Ranjan
=============================================================
 What this script teaches:
   - Generating realistic synthetic data
   - Pandas basics: read, inspect, clean
   - Handling dtypes, nulls, duplicates
   - Derived columns (Year, Month, Profit Margin)
   - Saving cleaned data for downstream use
=============================================================
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# ── Reproducibility ────────────────────────────────────────
random.seed(42)
np.random.seed(42)

# ── 1. GENERATE SYNTHETIC SUPERSTORE DATA ──────────────────
print("=" * 55)
print(" STEP 1: Generating Superstore Dataset")
print("=" * 55)

categories = {
    "Technology": {
        "sub": ["Phones", "Computers", "Accessories", "Copiers"],
        "products": [
            "Apple iPhone 14", "Dell XPS 15", "Logitech MX Keys",
            "Canon imageCLASS MF", "Samsung Galaxy S23", "HP Pavilion Laptop",
            "Jabra Evolve2 85", "Cisco IP Phone 8845", "Microsoft Surface Pro 9",
            "Belkin USB-C Hub", "Sony WH-1000XM5", "Brother HL-L2350DW Printer",
        ],
    },
    "Furniture": {
        "sub": ["Chairs", "Tables", "Bookcases", "Furnishings"],
        "products": [
            "IKEA Markus Chair", "HON 5-Shelf Bookcase", "Sauder L-Shaped Desk",
            "Steelcase Leap V2 Chair", "Realspace Magellan Desk", "Bush Series A Bookcase",
            "Eldon Symmetry Bookends", "Global Upholstery Task Chair",
            "Bretford CR4500 Training Table", "Advantus Super Stacker",
            "Chromcraft Rectangular Conference Table", "Tenex Chairmat",
        ],
    },
    "Office Supplies": {
        "sub": ["Binders", "Paper", "Storage", "Art", "Labels", "Fasteners", "Envelopes"],
        "products": [
            "Avery 5-Tab Dividers", "Staples Copy Paper 500-Sheet",
            "Storex Plastic File Box", "Dixon Ticonderoga Pencils 12-Pack",
            "Avery 1-5/8 Round Labels", "Acme Magnetic Staple Remover",
            "Wausau Papers Astrobrights", "Fiskars Softgrip Scissors",
            "Smead Pressboard File Folders", "Boise X-9 Multi-Use Copy Paper",
            "GBC Ibimaster Binding Machine", "Tops Docket Gold Writing Pad",
        ],
    },
}

regions = {
    "West":    ["California", "Washington", "Oregon", "Nevada", "Arizona"],
    "East":    ["New York", "Pennsylvania", "New Jersey", "Virginia", "Florida"],
    "Central": ["Texas", "Illinois", "Ohio", "Michigan", "Minnesota"],
    "South":   ["Georgia", "North Carolina", "Tennessee", "Alabama", "Louisiana"],
}

segments   = ["Consumer", "Corporate", "Home Office"]
ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]

start_date = datetime(2020, 1, 1)
end_date   = datetime(2023, 12, 31)
total_days = (end_date - start_date).days

rows = []
for i in range(9994):
    category = random.choice(list(categories.keys()))
    sub_cat  = random.choice(categories[category]["sub"])
    product  = random.choice(categories[category]["products"])
    region   = random.choice(list(regions.keys()))
    state    = random.choice(regions[region])
    segment  = random.choice(segments)

    order_date = start_date + timedelta(days=random.randint(0, total_days))
    ship_date  = order_date + timedelta(days=random.randint(1, 7))

    qty = random.randint(1, 14)

    if category == "Technology":
        unit_price = round(random.uniform(20, 1800), 2)
    elif category == "Furniture":
        unit_price = round(random.uniform(50, 1500), 2)
    else:
        unit_price = round(random.uniform(3, 200), 2)

    discount = random.choice([0, 0, 0, 0.10, 0.20, 0.30, 0.40, 0.50])
    sales    = round(unit_price * qty * (1 - discount), 2)

    if category == "Technology":
        profit_pct = random.uniform(0.10, 0.35)
    elif category == "Furniture":
        profit_pct = random.uniform(-0.10, 0.25)
    else:
        profit_pct = random.uniform(0.05, 0.40)

    profit = round(sales * profit_pct, 2)

    rows.append({
        "Row ID":       i + 1,
        "Order ID":     f"CA-{order_date.year}-{random.randint(100000, 999999)}",
        "Order Date":   order_date.strftime("%Y-%m-%d"),
        "Ship Date":    ship_date.strftime("%Y-%m-%d"),
        "Ship Mode":    random.choice(ship_modes),
        "Customer ID":  f"CU-{random.randint(10000, 99999)}",
        "Customer Name":f"Customer {random.randint(1, 793)}",
        "Segment":      segment,
        "Country":      "United States",
        "City":         f"{state[:4].title()} City",
        "State":        state,
        "Region":       region,
        "Product ID":   f"PROD-{random.randint(10000, 99999)}",
        "Category":     category,
        "Sub-Category": sub_cat,
        "Product Name": product,
        "Sales":        sales,
        "Quantity":     qty,
        "Discount":     discount,
        "Profit":       profit,
    })

df_raw = pd.DataFrame(rows)
raw_path = "data/raw/superstore_raw.csv"
df_raw.to_csv(raw_path, index=False)
print(f"✅  Raw dataset saved → {raw_path}")
print(f"    Shape: {df_raw.shape[0]:,} rows × {df_raw.shape[1]} columns\n")


# ── 2. DATA CLEANING ────────────────────────────────────────
print("=" * 55)
print(" STEP 2: Data Cleaning")
print("=" * 55)

df = pd.read_csv(raw_path)

# ── 2a. Inspect ──────────────────────────────────────────
print("\n📋 First look:")
print(df.head(3).to_string())

print("\n📊 Data types:")
print(df.dtypes)

print("\n🔍 Missing values:")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.any() else "   None — clean dataset!")

print(f"\n🔁 Duplicate rows: {df.duplicated().sum()}")

# ── 2b. Fix Dtypes ────────────────────────────────────────
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"]  = pd.to_datetime(df["Ship Date"])
print("\n✅  Converted Order Date and Ship Date to datetime")

# ── 2c. Derived Columns ──────────────────────────────────
df["Year"]           = df["Order Date"].dt.year
df["Month"]          = df["Order Date"].dt.month
df["Month Name"]     = df["Order Date"].dt.strftime("%b")          # Jan, Feb …
df["Quarter"]        = df["Order Date"].dt.to_period("Q").astype(str)
df["YearMonth"]      = df["Order Date"].dt.to_period("M").astype(str)
df["Ship Days"]      = (df["Ship Date"] - df["Order Date"]).dt.days
df["Profit Margin"]  = (df["Profit"] / df["Sales"]).round(4)       # e.g. 0.2345

print("✅  Added derived columns: Year, Month, Quarter, YearMonth, Ship Days, Profit Margin")

# ── 2d. Validate ─────────────────────────────────────────
assert (df["Ship Days"] >= 0).all(), "Negative ship days found!"
assert df["Sales"].gt(0).all(),      "Non-positive Sales found!"
print("✅  Business rule validations passed")

# ── 2e. Save cleaned data ────────────────────────────────
clean_path = "data/processed/superstore_clean.csv"
df.to_csv(clean_path, index=False)
print(f"\n✅  Cleaned dataset saved → {clean_path}")
print(f"    Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")

# ── 3. QUICK SUMMARY STATS ──────────────────────────────────
print("\n" + "=" * 55)
print(" STEP 3: Quick Business Metrics Preview")
print("=" * 55)
print(f"  Total Sales  : ${df['Sales'].sum():>14,.2f}")
print(f"  Total Profit : ${df['Profit'].sum():>14,.2f}")
print(f"  Avg Margin   :  {df['Profit Margin'].mean()*100:>13.2f}%")
print(f"  Total Orders :  {df['Order ID'].nunique():>13,}")
print(f"  Date Range   :  {df['Order Date'].min().date()} → {df['Order Date'].max().date()}")
print("\n✅  Data cleaning complete. Ready for SQL analysis.\n")
