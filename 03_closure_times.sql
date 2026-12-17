-- Which busy request types take longest to close?
-- Median hours, among types with at least 100 valid closed cases.
WITH valid AS (
  SELECT type_name,
         (julianday(closed_at) - julianday(opened_at)) * 24.0 AS hours_open,
         ROW_NUMBER() OVER (
           PARTITION BY type_name
           ORDER BY (julianday(closed_at) - julianday(opened_at))
         ) AS rn,
         COUNT(*) OVER (PARTITION BY type_name) AS n
  FROM cases
  WHERE status = 0
    AND opened_at IS NOT NULL
    AND closed_at IS NOT NULL
    AND julianday(closed_at) >= julianday(opened_at)
)
SELECT type_name,
       n AS valid_cases,
       ROUND(AVG(hours_open), 1) AS median_hours_to_close
FROM valid
WHERE n >= 100
  AND rn IN ((n + 1) / 2, (n + 2) / 2)
GROUP BY type_name
ORDER BY median_hours_to_close DESC;

