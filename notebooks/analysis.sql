USE ecommerce_funnel;

-- Query 1: Funnel drop-off with LAG
SELECT
    stage,
    users,
    LAG(users) OVER (ORDER BY stage_order) AS prev_stage_users,
    ROUND(
        (users - LAG(users) OVER (ORDER BY stage_order)) * 100.0 /
        NULLIF(LAG(users) OVER (ORDER BY stage_order), 0)
    , 2) AS drop_off_pct
FROM (
    SELECT 1 AS stage_order, 'Homepage'     AS stage, SUM(Homepage)      AS users FROM sessions
    UNION ALL
    SELECT 2, 'Product View',  SUM(Product_View)  FROM sessions
    UNION ALL
    SELECT 3, 'Add to Cart',   SUM(Add_to_Cart)   FROM sessions
    UNION ALL
    SELECT 4, 'Checkout',      SUM(Checkout)       FROM sessions
    UNION ALL
    SELECT 5, 'Payment',       SUM(Payment)        FROM sessions
) funnel
ORDER BY stage_order;

-- Query 2: Device conversion with RANK
SELECT
    Device_Type,
    COUNT(*) AS total_sessions,
    SUM(Payment) AS conversions,
    ROUND(SUM(Payment) * 100.0 / COUNT(*), 2) AS conversion_rate_pct,
    ROUND(SUM(Revenue), 2) AS total_revenue,
    RANK() OVER (
        ORDER BY SUM(Payment) * 100.0 / COUNT(*) DESC
    ) AS conversion_rank
FROM sessions
GROUP BY Device_Type
ORDER BY conversion_rank;

-- Query 3: Traffic source revenue ranking
SELECT
    Traffic_Source,
    COUNT(*) AS total_sessions,
    SUM(Payment) AS conversions,
    ROUND(SUM(Payment) * 100.0 / COUNT(*), 2) AS conversion_rate_pct,
    ROUND(AVG(Revenue), 2) AS avg_order_value,
    RANK() OVER (ORDER BY SUM(Revenue) DESC) AS revenue_rank
FROM sessions
GROUP BY Traffic_Source
ORDER BY revenue_rank;

-- Query 4: Monthly revenue trend with LAG growth rate
WITH monthly AS (
    SELECT
        DATE_FORMAT(Visit_Date, '%Y-%m') AS month,
        ROUND(SUM(Revenue), 2)           AS monthly_revenue,
        COUNT(DISTINCT Session_ID)        AS sessions
    FROM sessions
    GROUP BY DATE_FORMAT(Visit_Date, '%Y-%m')
)
SELECT
    month,
    monthly_revenue,
    sessions,
    LAG(monthly_revenue) OVER (ORDER BY month) AS prev_month_revenue,
    ROUND(
        (monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY month)) * 100.0 /
        NULLIF(LAG(monthly_revenue) OVER (ORDER BY month), 0)
    , 2) AS revenue_growth_pct
FROM monthly
ORDER BY month;

-- Query 5: Cohort retention analysis
WITH first_purchase AS (
    SELECT
        User_ID,
        DATE_FORMAT(MIN(Visit_Date), '%Y-%m') AS cohort_month
    FROM sessions
    WHERE Payment = 1
    GROUP BY User_ID
)
SELECT
    fp.cohort_month,
    DATE_FORMAT(s.Visit_Date, '%Y-%m') AS order_month,
    COUNT(DISTINCT s.User_ID)          AS returning_users,
    ROUND(
        COUNT(DISTINCT s.User_ID) * 100.0 /
        MAX(cohort_size.size)
    , 2) AS retention_rate_pct
FROM sessions s
JOIN first_purchase fp ON s.User_ID = fp.User_ID
JOIN (
    SELECT cohort_month, COUNT(*) AS size
    FROM first_purchase
    GROUP BY cohort_month
) cohort_size ON fp.cohort_month = cohort_size.cohort_month
WHERE s.Payment = 1
GROUP BY fp.cohort_month, DATE_FORMAT(s.Visit_Date, '%Y-%m')
ORDER BY fp.cohort_month, order_month;
