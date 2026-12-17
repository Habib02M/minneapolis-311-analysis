-- Where is the 7-day close rate lowest?
-- Cases opened Jan-Nov; share closed within 168 hours. Types with 100+ cases.
SELECT type_name,
       COUNT(*) AS eligible_cases,
       SUM(CASE WHEN status = 0
                 AND closed_at IS NOT NULL
                 AND (julianday(closed_at) - julianday(opened_at)) * 24.0 <= 168
                THEN 1 ELSE 0 END) AS closed_within_7d,
       ROUND(100.0 * SUM(CASE WHEN status = 0
                 AND closed_at IS NOT NULL
                 AND (julianday(closed_at) - julianday(opened_at)) * 24.0 <= 168
                THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_closed_within_7d
FROM cases
WHERE opened_at IS NOT NULL
  AND opened_at < '2025-12-01'
GROUP BY type_name
HAVING COUNT(*) >= 100
ORDER BY pct_closed_within_7d ASC;

