# Write your MySQL query statement below
WITH user_events AS (
    SELECT
        user_id,
        plan_name AS current_plan,
        monthly_amount AS current_monthly_amount,
        event_type,
        MAX(monthly_amount) OVER (PARTITION BY user_id) AS max_historical_amount,
        SUM(CASE WHEN event_type = 'downgrade' THEN 1 ELSE 0 END)
            OVER (PARTITION BY user_id)
            AS downgrades,
        MIN(event_date) OVER (PARTITION BY user_id) AS min_date,
        MAX(event_date) OVER (PARTITION BY user_id) AS max_date,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_date DESC, event_id DESC) AS rnk
    FROM
        subscription_events
)

SELECT
    user_id,
    current_plan,
    current_monthly_amount,
    max_historical_amount,
    DATEDIFF(max_date, min_date) AS days_as_subscriber
FROM user_events
WHERE
    rnk = 1
    AND current_plan != 'cancel'
    AND downgrades > 0
    AND current_monthly_amount / max_historical_amount < 0.5
    AND DATEDIFF(max_date, min_date) >= 60
ORDER BY days_as_subscriber DESC, user_id ASC
