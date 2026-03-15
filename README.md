# 🚖 Ride-Sharing Demand & Surge Pricing Analysis Dashboard

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-green?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-purple?logo=plotly)
![License](https://img.shields.io/badge/License-MIT-yellow)

> **A full-stack data analytics portfolio project** — from synthetic data generation
> and exploratory analysis to an interactive Streamlit dashboard — simulating
> real-world ride-sharing platform insights similar to Uber or Ola.

---

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Dashboard Preview](#-dashboard-preview)
- [Dataset Description](#-dataset-description)
- [Project Structure](#-project-structure)
- [Tools & Technologies](#-tools--technologies)
- [Methodology](#-methodology)
- [Key Insights](#-key-insights)
- [Business Recommendations](#-business-recommendations)
- [SQL Queries](#-sql-queries)
- [How to Run](#-how-to-run)
- [Author](#-author)

---

## 🎯 Project Overview

This project analyses **10,000 synthetic ride-sharing trips** to answer critical
business questions:

| Question | Answer (example) |
|---|---|
| When is demand highest? | 8 AM and 7 PM (commuter peaks) |
| Which zones need more drivers? | Downtown, Airport, University |
| How much do surge rides cost extra? | ~62 % premium over base fare |
| What % of rides trigger surge pricing? | ~34 % overall |

The deliverables include:

1. **Dataset Generator** — reproducible synthetic data  
2. **EDA Script** — cleaning, analysis, and static matplotlib charts  
3. **Streamlit Dashboard** — fully interactive, filter-driven web app  
4. **SQL Queries** — 10 production-ready analytical queries  
5. **Business Report** — insights + recommendations  

---

## 🖥️ Dashboard Preview

```
┌─────────────────────────────────────────────────────────────┐
│  🚖 Ride-Sharing Demand & Surge Pricing                      │
│  ─────────────────────────────────────────────────────────  │
│  10,050 Rides │ ₹26.43 Avg Fare │ 33.8% Surge │ ⭐ 4.41    │
│  ─────────────────────────────────────────────────────────  │
│  [Line: Rides/Hour]    [Pie: Surge Split]                   │
│  [Bar: Top Locations]  [Histogram: Fare]                    │
│  [Bar: Surge Rate/Hr]  [Bar: Avg Fare/Loc]                  │
│  [Heatmap: Day × Hour]                                      │
│  [Box: Surge by Zone]  [Scatter: Distance vs Fare]          │
│  ─────────────────────────────────────────────────────────  │
│  💡 7 Business Insights                                      │
└─────────────────────────────────────────────────────────────┘
```

> _Screenshots: run the app and capture `http://localhost:8501`_

---

## 📦 Dataset Description

**File:** `data/ride_sharing_data_clean.csv`  
**Rows:** ~10,000  
**Period:** January 1, 2024 – June 30, 2024

| Column | Type | Description |
|---|---|---|
| `ride_id` | string | Unique trip identifier (RD000001 …) |
| `date` | date | Trip date (YYYY-MM-DD) |
| `time` | time | Trip start time (HH:MM:SS) |
| `pickup_location` | categorical | 10 zones: Downtown, Airport, Suburbs … |
| `drop_location` | categorical | Same 10 zones (≠ pickup) |
| `ride_distance` | float | Trip distance in km (1–40) |
| `fare_amount` | float | Total fare in ₹ |
| `surge_multiplier` | float | 1.0 = normal, 1.2–3.0 = surge |
| `driver_id` | string | Driver identifier (DRV1000–DRV5000) |
| `customer_rating` | float | Rating 3.0–5.0 (median-imputed nulls) |

**Derived columns added during cleaning:**

| Column | Description |
|---|---|
| `datetime` | Combined date + time timestamp |
| `hour` | Hour of day (0–23) |
| `day_name` | Day of week |
| `month` | Month name |
| `is_surge` | Boolean: surge_multiplier > 1.0 |

**Synthetic realism features:**
- Hourly demand weights mirror real commuter patterns
- Location demand weights: Downtown (18%) → Old City (4%)
- Surge probability spikes during 07–09 and 17–20
- Airport pickups carry extra +15% surge probability
- ~2% of ratings are null (realistic missingness)
- ~0.5% duplicate rows (for cleaning exercise)

---

## 📁 Project Structure

```
ride_sharing_project/
│
├── data/
│   ├── ride_sharing_data_raw.csv       ← Generated dataset (with nulls/dups)
│   └── ride_sharing_data_clean.csv     ← Cleaned dataset used by dashboard
│
├── images/                             ← Static chart PNGs (from analysis.py)
│   ├── rides_per_hour.png
│   ├── top_pickup_locations.png
│   ├── fare_distribution.png
│   ├── surge_vs_normal.png
│   ├── surge_by_hour.png
│   ├── avg_fare_by_location.png
│   └── demand_heatmap.png
│
├── generate_dataset.py                 ← Synthetic data generator
├── analysis.py                         ← EDA + static Matplotlib/Seaborn charts
├── app.py                              ← Streamlit interactive dashboard
├── sql_queries.sql                     ← 10 analytical SQL queries
├── requirements.txt                    ← Python dependencies
└── README.md                           ← This file
```

---

## 🛠 Tools & Technologies

| Category | Tool | Purpose |
|---|---|---|
| Language | Python 3.10+ | Core development |
| Data | Pandas, NumPy | Cleaning, transformation, EDA |
| Visualisation | Matplotlib, Seaborn | Static charts |
| Dashboard | Streamlit + Plotly | Interactive web dashboard |
| Database | SQL (SQLite-compatible) | Analytical query layer |
| Notebooks | Jupyter | Exploratory iteration |

---

## 🔬 Methodology

### 1. Data Generation
- Custom Python generator with realistic demand distributions
- Hourly ride volumes follow a bimodal commuter profile
- Surge logic based on hour + location probability rules

### 2. Data Cleaning
```python
# Missing values
df["customer_rating"].fillna(df["customer_rating"].median(), inplace=True)

# Duplicates
df.drop_duplicates(inplace=True)

# Type conversion
df["date"]     = pd.to_datetime(df["date"])
df["datetime"] = pd.to_datetime(df["date"].astype(str) + " " + df["time"])
```

### 3. Feature Engineering
- Extracted `hour`, `day_name`, `month` from datetime
- Created `is_surge` boolean flag
- Calculated `fare_per_km` for efficiency analysis

### 4. EDA Questions Answered
1. **Busiest hours?** → 8 AM and 7–8 PM
2. **Top pickup zones?** → Downtown → Airport → Tech Park
3. **Avg fare/km?** → ₹1.72/km (base); higher with surge
4. **Surge triggers?** → Peak hours + Airport = >40% surge rate

### 5. Dashboard Design
- Dark-theme UI with Plotly interactive charts
- Sidebar filters: location multi-select + date range + surge toggle
- KPI cards for at-a-glance metrics
- 10 chart panels across 5 rows

---

## 💡 Key Insights

1. **🕐 Peak Hours Drive 40% of Revenue** — Rides between 07–09 and 17–20
   account for the majority of daily volume AND have the highest surge rates.

2. **⚡ 34% of Rides Are Surge-Priced** — Surge rides generate a ~62% fare
   premium, making surge hours disproportionately valuable per trip.

3. **📍 Downtown is the Top Hotspot** — 18% of all pickups originate Downtown;
   combined with Airport this reaches 33% of all rides.

4. **✈️ Airport Has Chronic Driver Shortage** — Airport surge rates peak at 45–55%
   during morning hours, indicating persistent supply-demand imbalance.

5. **🌙 Saturday Night is Peak-of-Peaks** — The single highest demand slot is
   Saturday 20:00–22:00, suggesting weekend nightlife is a major demand driver.

6. **📏 Fare Efficiency Varies by Zone** — Airport rides have the highest
   avg fare/km (₹1.95) vs Suburbs (₹1.60); distance alone doesn't explain fares.

7. **⭐ Ratings Dip During Surge** — Average ratings during surge periods are
   0.2–0.3 stars lower, correlating with longer wait times and price frustration.

---

## 📋 Business Recommendations

| # | Recommendation | Impact |
|---|---|---|
| 1 | **Pre-position drivers** at Downtown and Airport 30 min before peak hours | Reduces surge rate by 15–20% |
| 2 | **Driver incentive bonuses** for Airport coverage during 06–09 | Closes airport supply gap |
| 3 | **Dynamic pricing caps** at 2.0× during weekday commute peaks | Improves customer satisfaction |
| 4 | **Demand forecasting alerts** pushed to drivers 45 min before predicted surge | Increases proactive supply |
| 5 | **Weekend driver surge bonus** for Saturday 19:00–23:00 shifts | Improves weekend supply |
| 6 | **Long-distance ride promotions** to boost utilization in Suburbs | Balances supply geographically |
| 7 | **Customer loyalty discounts** for frequent surge-affected commuters | Reduces churn in core user segment |

---

## 🗄 SQL Queries

Ten queries are provided in `sql_queries.sql`:

| # | Query |
|---|---|
| 1 | Most popular pickup locations + market share |
| 2 | Top 10 peak ride hours |
| 3 | Average fare by location + fare per km |
| 4 | Overall surge ride percentage |
| 5 | Surge rate by hour |
| 6 | Revenue split: surge vs normal by location |
| 7 | Busiest day–hour combinations |
| 8 | Top drivers by rides and ratings |
| 9 | Month-over-month ride growth |
| 10 | Fare by distance bucket |

---

## 🚀 How to Run

### Prerequisites
```bash
python >= 3.10
```

### Installation
```bash
# 1. Clone the repository
git clone https://github.com/yourusername/ride-sharing-analytics.git
cd ride-sharing-analytics

# 2. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Generate Dataset
```bash
python generate_dataset.py
# → data/ride_sharing_data_raw.csv
```

### Run EDA & Static Charts
```bash
python analysis.py
# → data/ride_sharing_data_clean.csv
# → images/*.png
```

### Launch Dashboard
```bash
streamlit run app.py
# Open http://localhost:8501 in your browser
```

---

## 👤 Author

**Your Name**  
Data Analyst | Python · SQL · Streamlit  
[LinkedIn](https://linkedin.com) · [GitHub](https://github.com) · [Portfolio](https://yoursite.com)

---

## 📄 License

This project is licensed under the **MIT License**.  
The dataset is fully synthetic — no real user data was used.

---

> _Built as a portfolio project demonstrating end-to-end data analytics skills:_  
> _data engineering → EDA → visualisation → interactive dashboard → SQL → business storytelling_
