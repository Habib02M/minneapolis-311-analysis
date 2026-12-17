-- When does demand spike? Monthly counts for the three busiest types.
WITH top3 AS (
  SELECT type_name
  FROM cases
  GROUP BY type_name
  ORDER BY COUNT(*) DESC
  LIMIT 3
),
months AS (
  WITH RECURSIVE m(n) AS (
    SELECT 1 UNION ALL SELECT n + 1 FROM m WHERE n < 12
  )
  SELECT n AS month_num FROM m
)
SELECT m.month_num AS month,
       t.type_name,
       COUNT(c.case_id) AS cases
FROM months m
CROSS JOIN top3 t
LEFT JOIN cases c
  ON c.type_name = t.type_name
 AND CAST(strftime('%m', c.opened_at) AS INTEGER) = m.month_num
GROUP BY m.month_num, t.type_name
ORDER BY t.type_name, m.month_num;

