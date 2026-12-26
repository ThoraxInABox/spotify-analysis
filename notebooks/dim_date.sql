WITH date_table AS (
    SELECT
        explode(
            sequence(
                make_date(year(current_date()) - 10, 1, 1),
                make_date(year(current_date()) + 1, 12, 31),
                interval 1 day
            )
        ) AS full_date
),
base AS (
    SELECT
        CAST(date_format(full_date, 'yyyyMMdd') AS INT) AS date_key,
        full_date,
        year(full_date) AS year,
        month(full_date) AS month,
        date_format(full_date, 'MMMM') AS month_name,
        date_format(full_date, 'MMM') AS month_short,
        year(full_date) * 100 + month(full_date) AS year_month_key,
        date_format(full_date, 'MMM-yyyy') AS year_month_name,
        quarter(full_date) AS quarter,
        concat(year(full_date), '-Q', quarter(full_date)) AS year_quarter,
        day(full_date) AS day,
        pmod(dayofweek(full_date) + 5, 7) + 1 AS day_of_week,
        date_format(full_date, 'EEEE') AS day_name
    FROM date_table
)
SELECT
    date_key,
    full_date,
    year,
    month,
    month_name,
    month_short,
    year_month_key,
    year_month_name,
    quarter,
    year_quarter,
    day,
    day_of_week,
    day_name,
    day_of_week >= 6 AS is_weekend,


    ------------------------------------------------------------------
    -- FLAGS
    ------------------------------------------------------------------
    full_date = current_date() AS is_today,
    year = year(current_date()) AS is_current_year,
    year = year(current_date()) - 1 AS is_prior_year,
    year = year(current_date()) AND full_date <= current_date() AS is_ytd,
    full_date >= add_months(date_trunc('month', current_date()), -11)
        AND full_date <= current_date() AS is_last_12_months,
    full_date > current_date() AS is_future_date,
    full_date < current_date() AS is_past_date,


    ------------------------------------------------------------------
    -- YEAR DISPLAY / SLICER
    ------------------------------------------------------------------
    CASE
        WHEN year = year(current_date()) THEN concat('Current Year (', year, ')')
        ELSE CAST(year AS STRING)
    END AS year_display,
    CASE
        WHEN year = year(current_date()) THEN 'Current Year'
        ELSE CAST(year AS STRING)
    END AS year_slicer,
    CASE
        WHEN year = year(current_date()) THEN 9999
        ELSE year
    END AS year_sort_order
FROM base
