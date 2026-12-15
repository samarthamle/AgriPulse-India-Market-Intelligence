USE railway;

SELECT * FROM vw_overall_market_kpis;

SELECT *
FROM vw_commodity_market_analysis
ORDER BY total_records DESC
LIMIT 5;

SELECT *
FROM vw_state_market_analysis
ORDER BY total_records DESC
LIMIT 5;

SELECT *
FROM vw_market_comparison_detail
WHERE commodity = 'Tomato'
  AND state = 'Maharashtra'
LIMIT 5;