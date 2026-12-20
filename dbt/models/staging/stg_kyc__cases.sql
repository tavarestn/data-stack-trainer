-- Camada de limpeza: um caso por linha, tipos certos, textos padronizados.
with source as (
    select * from {{ source('kyc', 'raw_kyc_cases') }}
),

ranked as (
    -- a carga às vezes manda o mesmo caso duas vezes: fica a versão mais nova
    select *,
           row_number() over (partition by case_id order by _loaded_at desc) as rn
    from source
)

select
    case_id,
    upper(customer_country)                         as customer_country,
    upper(risk_level)                               as risk_level,
    queue,
    cast(created_at as timestamp)                   as created_at,   -- UTC
    cast(nullif(closed_at, '') as timestamp)        as closed_at,
    nullif(upper(decision), '')                     as decision,
    analyst_id
from ranked
where rn = 1
