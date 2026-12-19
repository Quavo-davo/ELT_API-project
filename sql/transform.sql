CREATE TABLE weather_clean AS
SELECT
    time::DATE AS time,
    temperature_2m_max
FROM weather;

SELECT *
FROM weather_clean
LIMIT 10;

SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_name = 'weather_clean';
