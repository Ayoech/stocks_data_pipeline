{{ config(
    materialized='table',
    unique_key='coin_id'
)}}

with source_data as (
    select * 
    from {{ source('crypto_raw', 'raw_stocks_data') }}
),

staged_crypto as (
    select
        cast(id as string) as coin_id,
        cast(symbol as string) as symbol,
        cast(full_name as string) as full_name,

        round(cast(value as numeric), 4) as current_value_usd,

        raw_payload_json,

        current_timestamp() as staged_at

    from source_data
    where id is not null
)

select * from staged_crypto
