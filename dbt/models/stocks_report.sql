{{ config(
    materialized='table'
)}}

with staged_data as (
    select * 
    from {{ ref('stg_stocks_data') }}
),

aggregated_report as (
    select
        coin_id,
        symbol,
        full_name,
        current_value_usd,
        case 
            when current_value_usd >= 1000 then 'High Value'
            when current_value_usd >= 1 then 'Mid Value'
            else 'Micro Value'
        end as asset_tier,
        staged_at as report_generated_at
    from staged_data
)

select * 
from aggregated_report
order by current_value_usd desc
