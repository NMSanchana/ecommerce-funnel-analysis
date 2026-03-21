# E-Commerce Funnel & Revenue Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat&logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=flat&logo=mysql)
![Tableau](https://img.shields.io/badge/Tableau-Public-lightblue?style=flat&logo=tableau)
![pandas](https://img.shields.io/badge/pandas-2.0-green?style=flat&logo=pandas)

> End-to-end funnel analysis on 2,038 e-commerce sessions across
> 5 user journey stages — combining Python pandas analysis, MySQL
> with advanced SQL window functions, and an interactive Tableau dashboard.

---

## Key Finding

**35% checkout drop-off** identified as the primary revenue leak.
Organic traffic generates the highest revenue per session.
Month-to-month revenue growth confirmed via LAG() analysis.

---

## Architecture
```
data_generation.py — synthetic dataset (2,038 sessions)
        │
        ▼
analysis.py — pandas funnel + cohort analysis
        │
        ▼
load_to_sql.py — loads into MySQL
        │
        ▼
   MySQL Database
   ┌─────────────────┐
   │    sessions     │  ← 2,038 rows
   └─────────────────┘
        │
        ▼
analysis.sql — advanced SQL window functions
        │
        ▼
Tableau Dashboard — interactive 5-view dashboard
```

---

## Tech Stack

| Category | Tools |
|----------|-------|
| Language | Python 3 |
| Data Generation | NumPy, pandas |
| Analysis | pandas (funnel, cohort, device, traffic) |
| Database | MySQL 8 |
| SQL Analytics | LAG(), RANK() OVER, CTEs, cohort analysis |
| Visualisation | Tableau Public |

---

## Dataset

Synthetic e-commerce dataset generated with realistic user behaviour:

| Column | Description |
|--------|-------------|
| User_ID | Unique user identifier |
| Session_ID | Unique session per user visit |
| Visit_Date | Date of visit (Jan–Jun 2024) |
| Device_Type | Mobile (60%) or Desktop (40%) |
| Traffic_Source | Organic (50%), Paid Ads (30%), Referral (20%) |
| Homepage | Always 1 — entry point |
| Product_View | 85% probability of viewing product |
| Add_to_Cart | 60% probability if product viewed |
| Checkout | 50% probability if cart added |
| Payment | 70% probability if checkout reached |
| Revenue | Random 500–5000 if payment made |

---

## Funnel Analysis
```
Homepage     → Product View  :  drop-off tracked
Product View → Add to Cart   :  drop-off tracked
Add to Cart  → Checkout      :  drop-off tracked
Checkout     → Payment       :  35% drop-off ← primary leak
```

---

## Advanced SQL Demonstrated
```sql
-- LAG() — stage-wise drop-off calculation
LAG(users) OVER (ORDER BY stage_order)

-- RANK() OVER — device conversion ranking  
RANK() OVER (ORDER BY SUM(Payment)*100.0/COUNT(*) DESC)

-- CTE + LAG() — monthly revenue growth rate
WITH monthly AS (
    SELECT DATE_FORMAT(Visit_Date,'%Y-%m') AS month,
           ROUND(SUM(Revenue),2) AS monthly_revenue
    FROM sessions GROUP BY month
)
SELECT *, LAG(monthly_revenue) OVER (ORDER BY month),
FROM monthly;

-- Cohort retention analysis
JOIN first_purchase fp ON s.User_ID = fp.User_ID
GROUP BY fp.cohort_month, order_month
```

---

## SQL Query Results

### Query 1 — Funnel drop-off with LAG()
![Funnel Drop-off](sql_screenscots/query1_funnel_dropoff.png)

### Query 2 — Device conversion with RANK()
![Device Conversion](sql_screenscots/query2_device_conversion.png)

### Query 3 — Traffic source revenue ranking
![Traffic Revenue](sql_screenscots/query3_traffic_revenue.png)

### Query 4 — Monthly revenue growth with LAG()
![Monthly Growth](sql_screenscots/query4_monthly_growth.png)

### Query 5 — Cohort retention analysis
![Cohort Retention](sql_screenscots/query5_cohort_retention.png)

---

## Dashboard

![E-Commerce Dashboard](dashboard/ecommerce_dashboard.png)

### Individual Views
| Funnel Analysis | Device Performance |
|---|---|
| ![](dashboard/funnel_analysis.png) | ![](dashboard/device_performance.png) |

| Monthly Revenue | Traffic Performance |
|---|---|
| ![](dashboard/monthly_revenue.png) | ![](dashboard/traffic_performance.png) |

---

## Tableau Public
[View Live Dashboard](https://public.tableau.com/app/profile/sanchana.nm/viz/EcommerceFunnelRevenueAnalyticsDashboard/Dashboard1)

---

## Project Structure
```
ecommerce-funnel-analysis/
├── notebooks/
│   ├── data_generation.py    ← synthetic dataset generation
│   ├── analysis.py           ← pandas funnel + cohort analysis
│   ├── load_to_sql.py        ← loads data into MySQL
│   └── analysis.sql          ← 5 advanced SQL queries
├── data/
│   ├── funnel_summary.csv
│   ├── device_summary.csv
│   ├── traffic_summary.csv
│   └── monthly_revenue.csv
├── dashboard/                ← Tableau screenshots
├── sql_screenscots/          ← SQL query screenshots
├── requirements.txt
└── README.md
```

---

## How to Run
```bash
# Install dependencies
pip install -r requirements.txt

# Generate dataset
python notebooks/data_generation.py

# Run pandas analysis
python notebooks/analysis.py

# Load into MySQL
python notebooks/load_to_sql.py

# Run SQL queries
# Open notebooks/analysis.sql in MySQL Workbench
```

---

## About

Built by **Sanchana N M** 
Aspiring Data Analyst