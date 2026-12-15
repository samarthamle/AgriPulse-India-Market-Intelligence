USE agripulse_db;
-- Overall market KPIs
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT commodity) AS total_commodities,
    COUNT(DISTINCT state) AS total_states,
    COUNT(DISTINCT district) AS total_districts,
    COUNT(DISTINCT market) AS total_markets,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS lowest_modal_price,
    MAX(modal_price) AS highest_modal_price
FROM agmarknet_prices;


-- Top 10 commodities by market coverage
SELECT
    commodity,
    COUNT(*) AS total_market_records,
    COUNT(DISTINCT state) AS total_states,
    COUNT(DISTINCT market) AS total_markets,
    ROUND(AVG(modal_price), 2) AS average_modal_price
FROM agmarknet_prices
GROUP BY commodity
ORDER BY total_market_records DESC
LIMIT 10;
-- Business insights
-- 1. Tomato leads: It has the highest number of records (557).
-- 2. Brinjal has broad coverage: It appears across 26 states and 538 markets.
-- 3. Green Chilli: Its average modal price is ₹5,087.27.
-- 4. Wheat: It has records from only 8 states, suggesting narrower geographical coverage in this dataset.
-- 5. Potato: It appears in 503 markets across 26 states

-- State-wise Agricultural Market Analysis
SELECT
    state,
    COUNT(*) AS total_records,
    COUNT(DISTINCT district) AS total_districts,
    COUNT(DISTINCT market) AS total_markets,
    COUNT(DISTINCT commodity) AS total_commodities,
    ROUND(AVG(modal_price), 2) AS average_modal_price
FROM agmarknet_prices
GROUP BY state
ORDER BY total_records DESC
LIMIT 10;

-- Business insights
-- 1. Tamil Nadu dominates the dataset
-- - 7,073 records.
-- - Approximately 40.3% of all records.
-- - This indicates uneven state-wise data coverage.
-- 2. Madhya Pradesh has the most markets

-- It has 274 distinct markets among these ten states.

-- 3. Maharashtra has strong commodity diversity

-- It reports 104 different commodities across 191 markets.

-- 4. Keralam has a higher average modal price

-- Its average is ₹6,904.91, but this does not necessarily mean agricultural products are more expensive there. 
-- Commodity mix and measurement units affect the comparison.

-- Most Expensive Commodities
SELECT
    commodity,
    COUNT(*) AS total_records,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_price,
    MAX(modal_price) AS maximum_price
FROM agmarknet_prices
GROUP BY commodity
HAVING COUNT(*) >= 10
ORDER BY average_modal_price DESC
LIMIT 10;

-- Business insights
-- 1. Jasmine ranks first: Average modal price is ₹1,20,800.
-- 2. Black pepper ranks second: Its minimum reported price is ₹54,000.
-- 3. Arecanut: Its prices vary considerably across reported markets.
-- 4. Sample size matters: Jasmine has only 10 records, so its average should be interpreted cautiously.
-- 5. Unit limitation: These prices should not be compared directly across commodities unless their measurement units are consistent.

-- Lowest-priced commodities
SELECT
    commodity,
    COUNT(*) AS total_records,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_price,
    MAX(modal_price) AS maximum_price
FROM agmarknet_prices
GROUP BY commodity
HAVING COUNT(*) >= 10
ORDER BY average_modal_price ASC
LIMIT 10;

-- Business insights
-- 1. Wood has the lowest average modal price at ₹811.11.
-- 2. Pumpkin has substantial coverage, with 300 records.
-- 3. Cabbage has 411 records, making it one of the most widely reported commodities.
-- 4. Spinach and Methi have unusually low minimum prices. These records deserve further investigation.
-- 5. Average prices across different commodities should not be interpreted as direct affordability comparisons because measurement units may differ.

-- Market-wise Price Comparison
SELECT
    state,
    district,
    market,
    COUNT(*) AS total_commodities,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MAX(modal_price) AS highest_modal_price
FROM agmarknet_prices
GROUP BY state, district, market
HAVING COUNT(*) >= 10
ORDER BY average_modal_price DESC
LIMIT 10;

-- Business insights
-- 1. Thodupuzha Market ranks first, with an average modal price of ₹56,964.29.
-- 2. APMC Mumbai has 68 records, the highest record count among these top 10 markets.
-- 3. Delhi appears twice, with separate fish/poultry/egg and flower markets.
-- 4. Kerala appears frequently in the ranking.
-- 5. Very high maximum prices may reflect expensive commodities rather than generally high prices across the market.


-- Commodity Price Range Analysis
SELECT
    commodity,
    COUNT(*) AS total_records,
    MIN(modal_price) AS minimum_price,
    MAX(modal_price) AS maximum_price,
    ROUND(MAX(modal_price) - MIN(modal_price), 2) AS price_difference
FROM agmarknet_prices
GROUP BY commodity
HAVING COUNT(*) >= 10
ORDER BY price_difference DESC
LIMIT 10;

-- Business insights
-- 1. Jasmine has the largest price difference: ₹2,27,500, based on 10 records.
-- 2. Green Chilli has a substantial difference despite having 458 records, making it worth investigating further.
-- 3. Garlic also shows a wide range, from ₹1 to ₹34,000.
-- 4. Low minimum prices should be investigated before drawing conclusions. They may reflect reporting or unit differences.

-- State-wise commodity price comparison
SELECT
    commodity,
    state,
    COUNT(*) AS total_records,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_price,
    MAX(modal_price) AS maximum_price
FROM agmarknet_prices
GROUP BY commodity, state
HAVING COUNT(*) >= 5
ORDER BY commodity, average_modal_price DESC;

-- Business insights
-- 1. Apple has a higher reported average modal price in Keralam than in the other listed states, but its sample contains only 5 records.
-- 2. Banana has a higher average in Tamil Nadu than in Keralam.
-- 3. Brinjal has a higher average in Tripura than in West Bengal and Tamil Nadu.
-- 4. Green Chilli has a higher average in Tripura (₹10,081.25) than in Tamil Nadu (₹5,965), despite Tamil Nadu having many more records. 
   
-- Focus on major commodities
SELECT
    commodity,
    state,
    COUNT(*) AS total_records,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_price,
    MAX(modal_price) AS maximum_price
FROM agmarknet_prices
WHERE commodity IN (
    'Tomato',
    'Onion',
    'Brinjal',
    'Potato',
    'Green Chilli'
)
GROUP BY commodity, state
HAVING COUNT(*) >= 10
ORDER BY commodity, average_modal_price DESC;

-- 2. Business insights
-- Insight 1 – Tripura has high reported vegetable prices.
-- Tripura recorded the highest average prices for both Brinjal and Green Chilli in this comparison.

-- Insight 2 – Keralam has high reported prices.
-- Keralam recorded the highest average prices for Onion and Tomato.

-- Insight 3 – Tamil Nadu has high Potato prices.
-- Tamil Nadu recorded an average Potato modal price of ₹4,011.44, compared with ₹987.83 in West Bengal.

-- Insight 4 – Madhya Pradesh frequently appears among the lower-price groups.
-- It recorded the lowest average prices for Brinjal, Green Chilli, Onion and Tomato.

-- Create first SQL ViewUSE agripulse_db;

CREATE OR REPLACE VIEW vw_overall_market_kpis AS
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT commodity) AS total_commodities,
    COUNT(DISTINCT state) AS total_states,
    COUNT(DISTINCT district) AS total_districts,
    COUNT(DISTINCT market) AS total_markets,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS lowest_modal_price,
    MAX(modal_price) AS highest_modal_price
FROM agmarknet_prices;

SELECT *
FROM vw_overall_market_kpis;

-- create a commodity analysis view
CREATE OR REPLACE VIEW vw_commodity_market_analysis AS
SELECT
    commodity,
    COUNT(*) AS total_records,
    COUNT(DISTINCT state) AS total_states,
    COUNT(DISTINCT market) AS total_markets,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_modal_price,
    MAX(modal_price) AS maximum_modal_price
FROM agmarknet_prices
GROUP BY commodity;

SELECT *
FROM vw_commodity_market_analysis
ORDER BY total_records DESC
LIMIT 10;

-- – Create a state-wise analysis view
CREATE OR REPLACE VIEW vw_state_market_analysis AS
SELECT
    state,
    COUNT(*) AS total_records,
    COUNT(DISTINCT district) AS total_districts,
    COUNT(DISTINCT market) AS total_markets,
    COUNT(DISTINCT commodity) AS total_commodities,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_modal_price,
    MAX(modal_price) AS maximum_modal_price
FROM agmarknet_prices
GROUP BY state;

SELECT *
FROM vw_state_market_analysis
ORDER BY total_records DESC
LIMIT 10;

-- Create a market comparison view
CREATE OR REPLACE VIEW vw_market_price_comparison AS
SELECT
    state,
    district,
    market,
    COUNT(*) AS total_records,
    COUNT(DISTINCT commodity) AS total_commodities,
    ROUND(AVG(modal_price), 2) AS average_modal_price,
    MIN(modal_price) AS minimum_modal_price,
    MAX(modal_price) AS maximum_modal_price
FROM agmarknet_prices
GROUP BY state, district, market;

SELECT *
FROM vw_market_price_comparison
ORDER BY average_modal_price DESC
LIMIT 10;

-- Improve market comparison reliability
SELECT *
FROM vw_market_price_comparison
WHERE total_records >= 5
ORDER BY average_modal_price DESC
LIMIT 10;

-- create a commodity-wise market ranking.
select
commodity,state,district,market,modal_price
from(
select
 commodity,  state, district, market, modal_price,
 ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY modal_price DESC)AS price_rank
            FROM agmarknet_prices ) ranked
            WHERE price_rank = 1
ORDER BY modal_price DESC
LIMIT 20;

-- Find the top 3 markets for each commodity
select
 commodity, state, district, market, modal_price, price_rank
 from(
 select
 commodity,  state, district,  market, modal_price, 
  ROW_NUMBER()  OVER (
            PARTITION BY commodity
            ORDER BY modal_price DESC
        ) AS price_rank
    FROM agmarknet_prices
) ranked
WHERE price_rank <= 3
ORDER BY commodity, price_rank;

-- Create a reusable top-market ranking view
-- Improved commodity-wise top 3 market ranking

CREATE OR REPLACE VIEW vw_commodity_top_market_ranking AS

SELECT
    commodity,
    state,
    district,
    market,
    total_records,
    average_modal_price,
    price_rank

FROM (
    SELECT
        commodity,
        state,
        district,
        market,
        total_records,
        average_modal_price,

        ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY average_modal_price DESC,
                     total_records DESC,
                     state,
                     market
        ) AS price_rank

    FROM (
        SELECT
            commodity,
            state,
            district,
            market,
            COUNT(*) AS total_records,
            ROUND(AVG(modal_price), 2) AS average_modal_price

        FROM agmarknet_prices

        GROUP BY
            commodity,
            state,
            district,
            market
    ) AS market_summary

) AS ranked_markets

WHERE price_rank <= 3;

SELECT *
FROM vw_commodity_top_market_ranking
WHERE commodity IN ('Tomato', 'Onion', 'Potato', 'Brinjal', 'Green Chilli')
ORDER BY commodity, price_rank;

SHOW FULL TABLES
WHERE Table_type = 'VIEW';
USE agripulse_db;


WITH commodity_summary AS (
    SELECT
        commodity,
        COUNT(*) AS total_records,
        ROUND(AVG(modal_price), 2) AS average_modal_price
    FROM agmarknet_prices
    GROUP BY commodity
    HAVING COUNT(*) >= 10
)
SELECT
    commodity,
    total_records,
    average_modal_price
FROM commodity_summary
ORDER BY average_modal_price DESC
LIMIT 10;


-- Rank commodities using RANK()
WITH commodity_summary AS (
    SELECT
        commodity,
        COUNT(*) AS total_records,
        ROUND(AVG(modal_price), 2) AS average_modal_price
    FROM agmarknet_prices
    GROUP BY commodity
    HAVING COUNT(*) >= 10
),
commodity_ranking AS (
    SELECT
        commodity,
        total_records,
        average_modal_price,
        RANK() OVER (
            ORDER BY average_modal_price DESC
        ) AS price_rank
    FROM commodity_summary
)
SELECT *
FROM commodity_ranking
ORDER BY price_rank
LIMIT 10;

-- Market-wise commodity price ranking
-
WITH state_commodity_ranking AS (
    SELECT
        state,
        commodity,
        market,
        modal_price,

        RANK() OVER (
            PARTITION BY state, commodity
            ORDER BY modal_price DESC
        ) AS price_rank

    FROM agmarknet_prices
)

SELECT
    state,
    commodity,
    market,
    modal_price,
    price_rank

FROM state_commodity_ranking

WHERE price_rank <= 3

ORDER BY state, commodity, price_rank;


SELECT
    state,
    commodity,
    modal_price,

    RANK() OVER (
        PARTITION BY state
        ORDER BY modal_price DESC
    ) AS normal_rank,

    DENSE_RANK() OVER (
        PARTITION BY state
        ORDER BY modal_price DESC
    ) AS dense_ranking

FROM agmarknet_prices
WHERE state = 'Andaman and Nicobar'
ORDER BY modal_price DESC
LIMIT 10;

-- the second-highest commodity price in each state
WITH state_commodity_summary AS (
    SELECT
        state,
        commodity,
        COUNT(*) AS total_records,
        ROUND(AVG(modal_price), 2) AS average_modal_price
    FROM agmarknet_prices
    GROUP BY state, commodity
    HAVING COUNT(*) >= 5
),

commodity_ranking AS (
    SELECT
        state,
        commodity,
        total_records,
        average_modal_price,
        DENSE_RANK() OVER (
            PARTITION BY state
            ORDER BY average_modal_price DESC
        ) AS price_rank
    FROM state_commodity_summary
)

SELECT *
FROM commodity_ranking
WHERE price_rank = 2
ORDER BY state;

-- Running Average of Commodity Prices
-- Running Average of Commodity Prices (Date-wise)

SELECT
    commodity,
    arrival_date,
    state,
    market,
    modal_price,

    ROUND(
        AVG(modal_price) OVER (
            PARTITION BY commodity
            ORDER BY arrival_date
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ), 2
    ) AS running_average_price

FROM agmarknet_prices

WHERE commodity IN (
    'Tomato',
    'Onion',
    'Potato'
)

ORDER BY commodity, arrival_date;

-- Calculate percentage difference from the commodity average

SELECT
    commodity,
    state,
    market,
    modal_price,
    ROUND(
        AVG(modal_price) OVER (
            PARTITION BY commodity
        ), 2
    ) AS commodity_average_price,

    ROUND(
        modal_price -
        AVG(modal_price) OVER (
            PARTITION BY commodity
        ), 2
    ) AS price_difference,

    ROUND(
        (
            modal_price -
            AVG(modal_price) OVER (
                PARTITION BY commodity
            )
        ) /
        NULLIF(
            AVG(modal_price) OVER (
                PARTITION BY commodity
            ), 0
        ) * 100, 2
    ) AS percentage_difference

FROM agmarknet_prices
WHERE commodity IN (
    'Tomato',
    'Onion',
    'Potato'
)
ORDER BY commodity, percentage_difference DESC;

-- Classify markets by price level
WITH market_price_analysis AS (
    SELECT
        commodity,
        state,
        market,
        modal_price,

        AVG(modal_price) OVER (
            PARTITION BY commodity
        ) AS commodity_average_price

    FROM agmarknet_prices
    WHERE commodity IN (
        'Tomato',
        'Onion',
        'Potato'
    )
)

SELECT
    commodity,
    state,
    market,
    modal_price,
    ROUND(commodity_average_price, 2)
        AS commodity_average_price,

    CASE
        WHEN modal_price > commodity_average_price
            THEN 'Above Average'
        WHEN modal_price < commodity_average_price
            THEN 'Below Average'
        ELSE 'Equal to Average'
    END AS price_category

FROM market_price_analysis
ORDER BY commodity, modal_price DESC;

-- Count markets in each price category
WITH market_price_analysis AS (
    SELECT
        commodity,
        state,
        market,
        modal_price,

        AVG(modal_price) OVER (
            PARTITION BY commodity
        ) AS commodity_average_price

    FROM agmarknet_prices
    WHERE commodity IN (
        'Tomato',
        'Onion',
        'Potato'
    )
),

classified_markets AS (
    SELECT
        commodity,
        CASE
            WHEN modal_price > commodity_average_price
                THEN 'Above Average'
            WHEN modal_price < commodity_average_price
                THEN 'Below Average'
            ELSE 'Equal to Average'
        END AS price_category
    FROM market_price_analysis
)

SELECT
    commodity,
    price_category,
    COUNT(*) AS total_market_records
FROM classified_markets
GROUP BY commodity, price_category
ORDER BY commodity, price_category;

-- Identify the cheapest and most expensive market for each commodity

WITH market_ranking AS (
    SELECT
        commodity,
        state,
        market,
        modal_price,

        ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY modal_price ASC
        ) AS cheapest_rank,

        ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY modal_price DESC
        ) AS expensive_rank

    FROM agmarknet_prices
    WHERE commodity IN (
        'Tomato',
        'Onion',
        'Potato'
    )
)

SELECT
    commodity,
    state,
    market,
    modal_price,

    CASE
        WHEN cheapest_rank = 1 THEN 'Cheapest Market'
        WHEN expensive_rank = 1 THEN 'Most Expensive Market'
    END AS market_category

FROM market_ranking
WHERE cheapest_rank = 1
   OR expensive_rank = 1
ORDER BY commodity, market_category;

-- Market Price Outlier Detection

-- 15.11 Market Price Outlier Detection using IQR
-- Compatible with MySQL 8.0.28

WITH ranked_prices AS (
    SELECT
        commodity,
        state,
        market,
        modal_price,

        ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY modal_price
        ) AS row_num,

        COUNT(*) OVER (
            PARTITION BY commodity
        ) AS total_count

    FROM agmarknet_prices
    WHERE commodity IN (
        'Tomato',
        'Onion',
        'Potato'
    )
),

quartile_points AS (
    SELECT
        commodity,
        total_count,

        MAX(CASE
            WHEN row_num = FLOOR(
                1 + (total_count - 1) * 0.25
            )
            THEN modal_price
        END) AS q1_lower,

        MAX(CASE
            WHEN row_num = CEIL(
                1 + (total_count - 1) * 0.25
            )
            THEN modal_price
        END) AS q1_upper,

        MAX(CASE
            WHEN row_num = FLOOR(
                1 + (total_count - 1) * 0.75
            )
            THEN modal_price
        END) AS q3_lower,

        MAX(CASE
            WHEN row_num = CEIL(
                1 + (total_count - 1) * 0.75
            )
            THEN modal_price
        END) AS q3_upper

    FROM ranked_prices
    GROUP BY commodity, total_count
),

quartiles AS (
    SELECT
        commodity,

        q1_lower +
        (
            (1 + (total_count - 1) * 0.25)
            - FLOOR(1 + (total_count - 1) * 0.25)
        ) * (q1_upper - q1_lower) AS q1,

        q3_lower +
        (
            (1 + (total_count - 1) * 0.75)
            - FLOOR(1 + (total_count - 1) * 0.75)
        ) * (q3_upper - q3_lower) AS q3

    FROM quartile_points
),

outlier_limits AS (
    SELECT
        commodity,
        q1,
        q3,
        q3 - q1 AS iqr,
        q1 - 1.5 * (q3 - q1) AS lower_limit,
        q3 + 1.5 * (q3 - q1) AS upper_limit
    FROM quartiles
)

SELECT
    r.commodity,
    r.state,
    r.market,
    r.modal_price,
    ROUND(o.q1, 2) AS q1,
    ROUND(o.q3, 2) AS q3,
    ROUND(o.lower_limit, 2) AS lower_limit,
    ROUND(o.upper_limit, 2) AS upper_limit,

    CASE
        WHEN r.modal_price < o.lower_limit
            THEN 'Low Outlier'
        WHEN r.modal_price > o.upper_limit
            THEN 'High Outlier'
    END AS outlier_status

FROM ranked_prices r
JOIN outlier_limits o
    ON r.commodity = o.commodity

WHERE r.modal_price < o.lower_limit
   OR r.modal_price > o.upper_limit

ORDER BY r.commodity, r.modal_price;

-- Outlier Summary by Commodity
WITH ranked_prices AS (
    SELECT
        commodity,
        modal_price,

        ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY modal_price
        ) AS row_num,

        COUNT(*) OVER (
            PARTITION BY commodity
        ) AS total_count

    FROM agmarknet_prices
    WHERE commodity IN (
        'Tomato',
        'Onion',
        'Potato'
    )
),

quartile_points AS (
    SELECT
        commodity,
        total_count,

        MAX(CASE
            WHEN row_num = FLOOR(
                1 + (total_count - 1) * 0.25
            )
            THEN modal_price
        END) AS q1_lower,

        MAX(CASE
            WHEN row_num = CEIL(
                1 + (total_count - 1) * 0.25
            )
            THEN modal_price
        END) AS q1_upper,

        MAX(CASE
            WHEN row_num = FLOOR(
                1 + (total_count - 1) * 0.75
            )
            THEN modal_price
        END) AS q3_lower,

        MAX(CASE
            WHEN row_num = CEIL(
                1 + (total_count - 1) * 0.75
            )
            THEN modal_price
        END) AS q3_upper

    FROM ranked_prices
    GROUP BY commodity, total_count
),

quartiles AS (
    SELECT
        commodity,

        q1_lower + (
            (1 + (total_count - 1) * 0.25)
            - FLOOR(1 + (total_count - 1) * 0.25)
        ) * (q1_upper - q1_lower) AS q1,

        q3_lower + (
            (1 + (total_count - 1) * 0.75)
            - FLOOR(1 + (total_count - 1) * 0.75)
        ) * (q3_upper - q3_lower) AS q3

    FROM quartile_points
),

outlier_limits AS (
    SELECT
        commodity,
        q1 - 1.5 * (q3 - q1) AS lower_limit,
        q3 + 1.5 * (q3 - q1) AS upper_limit
    FROM quartiles
)

SELECT
    r.commodity,
    COUNT(*) AS total_records,

    SUM(CASE
        WHEN r.modal_price < o.lower_limit THEN 1
        ELSE 0
    END) AS low_outliers,

    SUM(CASE
        WHEN r.modal_price > o.upper_limit THEN 1
        ELSE 0
    END) AS high_outliers,

    SUM(CASE
        WHEN r.modal_price < o.lower_limit
          OR r.modal_price > o.upper_limit
        THEN 1
        ELSE 0
    END) AS total_outliers

FROM ranked_prices r
JOIN outlier_limits o
    ON r.commodity = o.commodity

GROUP BY r.commodity
ORDER BY total_outliers DESC;

-- Outlier Percentage by Commodity
-- 15.13 IQR Outlier Percentage by Commodity

WITH ranked_prices AS (
    SELECT
        commodity,
        modal_price,
        ROW_NUMBER() OVER (
            PARTITION BY commodity
            ORDER BY modal_price
        ) AS row_num,
        COUNT(*) OVER (
            PARTITION BY commodity
        ) AS total_count
    FROM agmarknet_prices
    WHERE commodity IN ('Tomato', 'Onion', 'Potato')
),

quartile_points AS (
    SELECT
        commodity,
        total_count,
        MAX(CASE
            WHEN row_num = FLOOR(1 + (total_count - 1) * 0.25)
            THEN modal_price
        END) AS q1_lower,
        MAX(CASE
            WHEN row_num = CEIL(1 + (total_count - 1) * 0.25)
            THEN modal_price
        END) AS q1_upper,
        MAX(CASE
            WHEN row_num = FLOOR(1 + (total_count - 1) * 0.75)
            THEN modal_price
        END) AS q3_lower,
        MAX(CASE
            WHEN row_num = CEIL(1 + (total_count - 1) * 0.75)
            THEN modal_price
        END) AS q3_upper
    FROM ranked_prices
    GROUP BY commodity, total_count
),

quartiles AS (
    SELECT
        commodity,
        q1_lower + (
            (1 + (total_count - 1) * 0.25)
            - FLOOR(1 + (total_count - 1) * 0.25)
        ) * (q1_upper - q1_lower) AS q1,
        q3_lower + (
            (1 + (total_count - 1) * 0.75)
            - FLOOR(1 + (total_count - 1) * 0.75)
        ) * (q3_upper - q3_lower) AS q3
    FROM quartile_points
),

outlier_limits AS (
    SELECT
        commodity,
        q1 - 1.5 * (q3 - q1) AS lower_limit,
        q3 + 1.5 * (q3 - q1) AS upper_limit
    FROM quartiles
),

outlier_summary AS (
    SELECT
        r.commodity,
        COUNT(*) AS total_records,
        SUM(CASE
            WHEN r.modal_price < o.lower_limit
              OR r.modal_price > o.upper_limit
            THEN 1
            ELSE 0
        END) AS total_outliers
    FROM ranked_prices r
    JOIN outlier_limits o
        ON r.commodity = o.commodity
    GROUP BY r.commodity
)

SELECT
    commodity,
    total_records,
    total_outliers,
    ROUND(
        total_outliers * 100.0 / total_records,
        2
    ) AS outlier_percentage
FROM outlier_summary
ORDER BY outlier_percentage DESC;

-- Market Price Distribution
SELECT
    commodity,
    COUNT(*) AS total_records,
    ROUND(MIN(modal_price), 2) AS minimum_price,
    ROUND(AVG(modal_price), 2) AS average_price,
    ROUND(MAX(modal_price), 2) AS maximum_price,
    ROUND(STDDEV_POP(modal_price), 2) AS price_std_deviation
FROM agmarknet_prices
WHERE commodity IN ('Tomato', 'Onion', 'Potato')
GROUP BY commodity
ORDER BY average_price DESC;

-- Coefficient of Variation (CV)
SELECT
    commodity,
    COUNT(*) AS total_records,
    ROUND(AVG(modal_price), 2) AS average_price,
    ROUND(STDDEV_POP(modal_price), 2) AS standard_deviation,
    ROUND(
        (STDDEV_POP(modal_price) / AVG(modal_price)) * 100,
        2
    ) AS coefficient_of_variation
FROM agmarknet_prices
WHERE commodity IN ('Tomato', 'Onion', 'Potato')
GROUP BY commodity
ORDER BY coefficient_of_variation DESC;

-- State-wise Price Distribution
SELECT
    commodity,
    state,
    COUNT(*) AS total_records,
    ROUND(AVG(modal_price), 2) AS average_price,
    ROUND(MIN(modal_price), 2) AS minimum_price,
    ROUND(MAX(modal_price), 2) AS maximum_price
FROM agmarknet_prices
WHERE commodity IN ('Tomato', 'Onion', 'Potato')
GROUP BY commodity, state
HAVING COUNT(*) >= 5
ORDER BY commodity, average_price DESC;

-- State-wise Commodity Price Ranking
-- 15.17 State-wise Commodity Price Ranking

WITH state_prices AS (
    SELECT
        commodity,
        state,
        COUNT(*) AS total_records,
        ROUND(AVG(modal_price), 2) AS average_price
    FROM agmarknet_prices
    WHERE commodity IN ('Tomato', 'Onion', 'Potato')
    GROUP BY commodity, state
    HAVING COUNT(*) >= 5
),

ranked_states AS (
    SELECT
        commodity,
        state,
        total_records,
        average_price,
        RANK() OVER (
            PARTITION BY commodity
            ORDER BY average_price DESC
        ) AS state_price_rank
    FROM state_prices
)

SELECT *
FROM ranked_states
ORDER BY commodity, state_price_rank;

SELECT *
FROM (
    SELECT
        state,
        commodity,
        market,
        modal_price,

        RANK() OVER (
            PARTITION BY state, commodity
            ORDER BY modal_price DESC
        ) AS price_rank

    FROM agmarknet_prices
) AS ranked_data

WHERE state = 'Maharashtra'
  AND commodity IN ('Tomato', 'Onion', 'Potato')

ORDER BY commodity, price_rank;

