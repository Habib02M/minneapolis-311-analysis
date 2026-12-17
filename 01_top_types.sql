-- What fills the queue? Top 10 request types by case count and share.
SELECT type_name,
       COUNT(*) AS cases,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM cases), 2) AS pct_of_all
FROM cases
GROUP BY type_name
ORDER BY cases DESC
LIMIT 10;

