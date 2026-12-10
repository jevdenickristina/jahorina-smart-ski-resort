
------------------------------------------------
-- AMAZON ATHENA SQL QUERIES
------------------------------------------------

-- 1. CREATE EXTERNAL TABLE

CREATE EXTERNAL TABLE IF NOT EXISTS jahorina_daily (
    date DATE,
    visitors INT,
    ski_passes INT,
    lift_rides INT,
    open_lifts INT,
    temperature_2m_mean DOUBLE,
    snowfall_sum DOUBLE,
    rain_sum DOUBLE,
    wind_speed_10m_max DOUBLE,
    is_public_holiday INT,
    holiday_name STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
    'separatorChar' = ',',
    'quoteChar' = '"',
    'skip.header.line.count' = '1'
)
STORED AS TEXTFILE
LOCATION 's3://jahorina-smart-ski-kj-2026/processed data/'
TBLPROPERTIES ('has_encrypted_data'='false');


-- 2. DATA QUALITY CHECK

SELECT
    COUNT(*) AS total_records,
    COUNT(date) AS non_null_dates,
    COUNT(visitors) AS non_null_visitors,
    COUNT(temperature_2m_mean) AS non_null_temperatures,
    COUNT(snowfall_sum) AS non_null_snowfall
FROM jahorina_db.jahorina_daily;


-- ------------------------------------------------
-- 3. WEEKDAY VS WEEKEND ANALYSIS
-- ------------------------------------------------

SELECT
    CASE
        WHEN day_of_week(CAST(date AS DATE)) IN (6, 7)
        THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    COUNT(*) AS number_of_days,
    ROUND(AVG(visitors), 2) AS average_visitors,
    MAX(visitors) AS maximum_visitors,
    MIN(visitors) AS minimum_visitors
FROM jahorina_db.jahorina_daily
GROUP BY 1
ORDER BY 1;


-- ------------------------------------------------
-- 4. PUBLIC HOLIDAY ANALYSIS
-- ------------------------------------------------

SELECT
    CASE
        WHEN is_public_holiday = 1
        THEN 'Public holiday'
        ELSE 'Regular day'
    END AS day_type,
    COUNT(*) AS number_of_days,
    ROUND(AVG(visitors), 2) AS average_visitors,
    MAX(visitors) AS maximum_visitors
FROM jahorina_db.jahorina_daily
GROUP BY 1
ORDER BY 1;


-- ------------------------------------------------
-- 5. SNOWFALL ANALYSIS
-- ------------------------------------------------

SELECT
    CASE
        WHEN snowfall_sum = 0 THEN 'No snowfall'
        WHEN snowfall_sum > 0 AND snowfall_sum <= 1 THEN 'Light snowfall'
        WHEN snowfall_sum > 1 AND snowfall_sum <= 5 THEN 'Moderate snowfall'
        ELSE 'Heavy snowfall'
    END AS snowfall_category,
    COUNT(*) AS number_of_days,
    ROUND(AVG(visitors), 2) AS average_visitors,
    ROUND(AVG(snowfall_sum), 2) AS average_snowfall
FROM jahorina_db.jahorina_daily
GROUP BY 1
ORDER BY 1;


-- ------------------------------------------------
-- 6. OPERATIONAL CAPACITY ANALYSIS
-- ------------------------------------------------

SELECT
    CASE
        WHEN visitors < 600 THEN 'Low demand'
        WHEN visitors < 900 THEN 'Medium demand'
        ELSE 'High demand'
    END AS demand_category,
    COUNT(*) AS number_of_days,
    ROUND(AVG(visitors), 2) AS average_visitors,
    ROUND(AVG(lift_rides), 2) AS average_lift_rides,
    ROUND(AVG(open_lifts), 2) AS average_open_lifts
FROM jahorina_db.jahorina_daily
GROUP BY 1
ORDER BY
    CASE
        WHEN demand_category = 'Low demand' THEN 1
        WHEN demand_category = 'Medium demand' THEN 2
        ELSE 3
    END;


-- ------------------------------------------------
-- 7. WEATHER COLLECTION SUCCESS
-- ------------------------------------------------

SELECT
    COUNT(*) AS expected_days,
    COUNT(temperature_2m_mean) AS collected_temperature,
    COUNT(snowfall_sum) AS collected_snowfall,
    COUNT(rain_sum) AS collected_rain,
    COUNT(wind_speed_10m_max) AS collected_wind,
    ROUND(
        100.0 * COUNT(temperature_2m_mean) / 121,
        2
    ) AS weather_collection_success_pct
FROM jahorina_db.jahorina_daily;


-- ------------------------------------------------
-- 8. VALID OPERATIONAL ROWS
-- ------------------------------------------------

SELECT
    COUNT(*) AS expected_rows,
    COUNT(
        CASE
            WHEN date IS NOT NULL
                AND visitors IS NOT NULL
                AND ski_passes IS NOT NULL
                AND lift_rides IS NOT NULL
                AND open_lifts IS NOT NULL
            THEN 1
        END
    ) AS valid_rows,
    ROUND(
        100.0 * COUNT(
            CASE
                WHEN date IS NOT NULL
                    AND visitors IS NOT NULL
                    AND ski_passes IS NOT NULL
                    AND lift_rides IS NOT NULL
                    AND open_lifts IS NOT NULL
                THEN 1
            END
        ) / COUNT(*),
        2
    ) AS valid_rows_percentage
FROM jahorina_db.jahorina_daily;


-- ------------------------------------------------
-- 9. OPERATIONAL AND WEATHER DATE MATCHING
-- ------------------------------------------------

SELECT
    COUNT(*) AS operational_dates,
    COUNT(CASE
            WHEN temperature_2m_mean IS NOT NULL
            THEN 1
        END
    ) AS matched_weather_dates,
    ROUND(
        100.0 * COUNT(CASE
                WHEN temperature_2m_mean IS NOT NULL
                THEN 1
            END
        ) / COUNT(*),
        2
    ) AS date_matching_percentage
FROM jahorina_db.jahorina_daily;


-- ------------------------------------------------
-- 10. CREATE TABLE FOR DAILY UPDATES
-- ------------------------------------------------

CREATE EXTERNAL TABLE IF NOT EXISTS jahorina_db.jahorina_daily_updates (
    date STRING,
    visitors STRING,
    ski_passes STRING,
    lift_rides STRING,
    open_lifts STRING,
    temperature_2m_mean STRING,
    snowfall_sum STRING,
    rain_sum STRING,
    wind_speed_10m_max STRING,
    is_public_holiday STRING,
    holiday_name STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
    'separatorChar' = ',',
    'quoteChar' = '"',
    'skip.header.line.count' = '1'
)
STORED AS TEXTFILE
LOCATION 's3://jahorina-smart-ski-kj-2026/processed data/daily/'
TBLPROPERTIES ('has_encrypted_data'='false');


-- ------------------------------------------------
-- 11. HISTORICAL DATA ONLY
-- ------------------------------------------------

CREATE OR REPLACE VIEW jahorina_db.jahorina_historical_only AS

SELECT *
FROM jahorina_db.jahorina_daily
WHERE "$path" =
's3://jahorina-smart-ski-kj-2026/processed data/jahorina_daily_combined.csv';


-- ------------------------------------------------
-- 12. COMBINE HISTORICAL DATA AND DAILY UPDATES
-- ------------------------------------------------

CREATE OR REPLACE VIEW jahorina_db.jahorina_all_data AS

WITH combined_data AS (

    SELECT
        CAST(date AS DATE) AS date,
        TRY_CAST(visitors AS INTEGER) AS visitors,
        TRY_CAST(ski_passes AS INTEGER) AS ski_passes,
        TRY_CAST(lift_rides AS INTEGER) AS lift_rides,
        TRY_CAST(open_lifts AS INTEGER) AS open_lifts,
        TRY_CAST(temperature_2m_mean AS DOUBLE) AS temperature_2m_mean,
        TRY_CAST(snowfall_sum AS DOUBLE) AS snowfall_sum,
        TRY_CAST(rain_sum AS DOUBLE) AS rain_sum,
        TRY_CAST(wind_speed_10m_max AS DOUBLE) AS wind_speed_10m_max,
        TRY_CAST(is_public_holiday AS INTEGER) AS is_public_holiday,
        holiday_name,
        1 AS source_priority
    FROM jahorina_db.jahorina_historical_only

    UNION ALL

    SELECT
        TRY_CAST(date AS DATE) AS date,
        TRY_CAST(visitors AS INTEGER) AS visitors,
        TRY_CAST(ski_passes AS INTEGER) AS ski_passes,
        TRY_CAST(lift_rides AS INTEGER) AS lift_rides,
        TRY_CAST(open_lifts AS INTEGER) AS open_lifts,
        TRY_CAST(temperature_2m_mean AS DOUBLE) AS temperature_2m_mean,
        TRY_CAST(snowfall_sum AS DOUBLE) AS snowfall_sum,
        TRY_CAST(rain_sum AS DOUBLE) AS rain_sum,
        TRY_CAST(wind_speed_10m_max AS DOUBLE) AS wind_speed_10m_max,
        TRY_CAST(is_public_holiday AS INTEGER) AS is_public_holiday,
        holiday_name,
        2 AS source_priority
    FROM jahorina_db.jahorina_daily_updates
),

ranked_data AS (

    SELECT *,
        ROW_NUMBER() OVER (
            PARTITION BY date
            ORDER BY source_priority DESC
        ) AS row_num
    FROM combined_data
)

SELECT
    date,
    visitors,
    ski_passes,
    lift_rides,
    open_lifts,
    temperature_2m_mean,
    snowfall_sum,
    rain_sum,
    wind_speed_10m_max,
    is_public_holiday,
    holiday_name
FROM ranked_data
WHERE row_num = 1;


-- ------------------------------------------------
-- 13. CHECK THE FINAL COMBINED DATASET
-- ------------------------------------------------

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT date) AS unique_dates,
    MIN(date) AS first_date,
    MAX(date) AS last_date
FROM jahorina_db.jahorina_all_data;


-- ------------------------------------------------
-- 14. VIEW THE LATEST DAILY OBSERVATIONS
-- ------------------------------------------------

SELECT
    date,
    visitors,
    snowfall_sum,
    is_public_holiday
FROM jahorina_db.jahorina_all_data
ORDER BY date DESC
LIMIT 5;
