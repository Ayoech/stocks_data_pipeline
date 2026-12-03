{{ config(
    materialized='table'
)}}

with staged_data as (
    select * 
    from {{ ref('stg_stocks_data') }}
),

daily_metrics as (
    select
        symbol,
        full_name,
        date(staged_at) as report_date,
        count(*) as snapshot_count,
        round(avg(current_value_usd), 4) as avg_value_usd,
        round(min(current_value_usd), 4) as min_value_usd,
        round(max(current_value_usd), 4) as max_value_usd,
        round(max(current_value_usd) - min(current_value_usd), 4) as daily_volatility_usd
    from staged_data
    group by
        symbol,
        full_name,
        date(staged_at)
)

select * 
from daily_metrics
order by 
    report_date desc,
    avg_value_usd desc
