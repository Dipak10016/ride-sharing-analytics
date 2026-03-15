-- ============================================================
-- sql_queries.sql
-- Ride-Sharing Demand & Surge Pricing Analysis
-- Compatible with: SQLite, PostgreSQL, MySQL
-- ============================================================

-- ── 1. Most Popular Pickup Locations ─────────────────────────────────────────
SELECT
    pickup_location,
    COUNT(ride_id)                                   AS total_rides,
    ROUND(COUNT(ride_id) * 100.0 / SUM(COUNT(ride_id)) OVER (), 2) AS ride_share_pct
FROM rides
GROUP BY pickup_location
ORDER BY total_rides DESC;


-- ── 2. Peak Ride Hours ────────────────────────────────────────────────────────
SELECT
    CAST(SUBSTR(time, 1, 2) AS INTEGER)              AS hour_of_day,
    COUNT(ride_id)                                   AS total_rides,
    ROUND(AVG(fare_amount), 2)                       AS avg_fare
FROM rides
GROUP BY hour_of_day
ORDER BY total_rides DESC
LIMIT 10;


-- ── 3. Average Fare by Pickup Location ───────────────────────────────────────
SELECT
    pickup_location,
    ROUND(AVG(fare_amount),      2)  AS avg_fare,
    ROUND(AVG(ride_distance),    2)  AS avg_distance_km,
    ROUND(AVG(fare_amount / ride_distance), 2) AS avg_fare_per_km,
    COUNT(ride_id)                   AS total_rides
FROM rides
GROUP BY pickup_location
ORDER BY avg_fare DESC;


-- ── 4. Surge Ride Percentage (Overall) ───────────────────────────────────────
SELECT
    COUNT(CASE WHEN surge_multiplier > 1.0 THEN 1 END)  AS surge_rides,
    COUNT(*)                                             AS total_rides,
    ROUND(
        COUNT(CASE WHEN surge_multiplier > 1.0 THEN 1 END) * 100.0 / COUNT(*),
        2
    )                                                    AS surge_pct
FROM rides;


-- ── 5. Surge Ride Percentage by Hour ─────────────────────────────────────────
SELECT
    CAST(SUBSTR(time, 1, 2) AS INTEGER) AS hour_of_day,
    COUNT(*)                            AS total_rides,
    SUM(CASE WHEN surge_multiplier > 1.0 THEN 1 ELSE 0 END) AS surge_rides,
    ROUND(
        SUM(CASE WHEN surge_multiplier > 1.0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    )                                   AS surge_pct
FROM rides
GROUP BY hour_of_day
ORDER BY surge_pct DESC;


-- ── 6. Revenue by Location (Surge vs Normal) ─────────────────────────────────
SELECT
    pickup_location,
    ROUND(SUM(CASE WHEN surge_multiplier > 1 THEN fare_amount ELSE 0 END), 2) AS surge_revenue,
    ROUND(SUM(CASE WHEN surge_multiplier = 1 THEN fare_amount ELSE 0 END), 2) AS normal_revenue,
    ROUND(SUM(fare_amount), 2)                                                 AS total_revenue
FROM rides
GROUP BY pickup_location
ORDER BY total_revenue DESC;


-- ── 7. Busiest Day–Hour Combination ──────────────────────────────────────────
SELECT
    -- SQLite: strftime('%w', date) → 0=Sunday … 6=Saturday
    CASE CAST(strftime('%w', date) AS INTEGER)
        WHEN 0 THEN 'Sunday'    WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'   WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'  WHEN 5 THEN 'Friday'
        ELSE 'Saturday'
    END                                          AS day_name,
    CAST(SUBSTR(time, 1, 2) AS INTEGER)          AS hour_of_day,
    COUNT(ride_id)                               AS total_rides
FROM rides
GROUP BY day_name, hour_of_day
ORDER BY total_rides DESC
LIMIT 10;


-- ── 8. Top Drivers by Rides & Avg Rating ─────────────────────────────────────
SELECT
    driver_id,
    COUNT(ride_id)               AS total_rides,
    ROUND(AVG(customer_rating), 2) AS avg_rating,
    ROUND(SUM(fare_amount), 2)   AS total_earnings
FROM rides
GROUP BY driver_id
ORDER BY total_rides DESC
LIMIT 20;


-- ── 9. Month-over-Month Ride Growth ──────────────────────────────────────────
SELECT
    strftime('%Y-%m', date)   AS month,
    COUNT(ride_id)            AS total_rides,
    ROUND(AVG(fare_amount), 2) AS avg_fare,
    SUM(CASE WHEN surge_multiplier > 1 THEN 1 ELSE 0 END) AS surge_rides
FROM rides
GROUP BY month
ORDER BY month;


-- ── 10. Correlation Proxy: Distance Buckets vs Avg Fare ──────────────────────
SELECT
    CASE
        WHEN ride_distance < 5  THEN '0–5 km'
        WHEN ride_distance < 10 THEN '5–10 km'
        WHEN ride_distance < 20 THEN '10–20 km'
        WHEN ride_distance < 30 THEN '20–30 km'
        ELSE '30+ km'
    END                           AS distance_bucket,
    COUNT(ride_id)                AS rides,
    ROUND(AVG(fare_amount), 2)    AS avg_fare,
    ROUND(AVG(surge_multiplier), 3) AS avg_surge_multiplier
FROM rides
GROUP BY distance_bucket
ORDER BY avg_fare;
