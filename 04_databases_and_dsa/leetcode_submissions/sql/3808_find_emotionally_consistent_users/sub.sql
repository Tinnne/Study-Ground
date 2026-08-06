# Write your MySQL query statement below
WITH ratios AS (
    SELECT 
        user_id, 
        reaction, 
        COUNT(*) / SUM(COUNT(*)) OVER(PARTITION BY user_id) AS ratio,
        SUM(COUNT(distinct content_id)) OVER(PARTITION BY user_id) AS frq
    FROM
        reactions 
    GROUP BY 
        user_id, 
        reaction
)
SELECT 
    user_id,
    reaction AS dominant_reaction,
    ROUND(ratio, 2) AS reaction_ratio
    -- , frq
FROM ratios
WHERE 
    ratio >= 0.6
    AND frq >= 5
ORDER BY ratio DESC, user_id ASC