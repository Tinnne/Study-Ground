# Write your MySQL query statement below
WITH eff_driver AS (
    SELECT
        driver_id,
        AVG(CASE WHEN MONTH(trip_date) <= 6 THEN distance_km / fuel_consumed END) AS first_eff,
        AVG(CASE WHEN MONTH(trip_date) > 6 THEN distance_km / fuel_consumed END) AS second_eff
        -- SUM(CASE WHEN MONTH(trip_date)<=6 THEN distance_km END)
        -- /SUM(CASE WHEN MONTH(trip_date)<=6 THEN fuel_consumed END) as first_eff,
        -- SUM(CASE WHEN MONTH(trip_date)>6 THEN distance_km END)
        -- /SUM(CASE WHEN MONTH(trip_date)>6 THEN fuel_consumed END) as second_eff
    FROM trips
    GROUP BY driver_id
    HAVING first_eff < second_eff
)

SELECT
    d.driver_id,
    d.driver_name,
    ROUND(e.first_eff, 2) AS first_half_avg,
    ROUND(e.second_eff, 2) AS second_half_avg,
    ROUND((e.second_eff - e.first_eff), 2) AS efficiency_improvement
FROM drivers AS d
INNER JOIN eff_driver AS e ON d.driver_id = e.driver_id
ORDER BY efficiency_improvement DESC, d.driver_name ASC
