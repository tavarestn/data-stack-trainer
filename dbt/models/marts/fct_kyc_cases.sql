-- Tabela de negócio: um caso por linha, com o que os painéis precisam.
with cases as (
    select * from {{ ref('stg_kyc__cases') }}
),

events as (
    select
        case_id,
        count(*)                                        as n_events,
        count_if(event_type = 'EDD_REVIEW') > 0         as has_edd_review,
        count_if(event_type = 'RFI_SENT') > 0           as has_rfi
    from {{ ref('stg_kyc__events') }}
    group by case_id
)

select
    c.case_id,
    c.customer_country,
    c.risk_level,
    c.queue,
    c.analyst_id,
    c.created_at,
    c.closed_at,
    c.decision,
    c.closed_at is not null                                 as is_closed,
    date_diff('minute', c.created_at, c.closed_at) / 60.0   as handling_hours,
    coalesce(e.n_events, 0)                                 as n_events,
    coalesce(e.has_edd_review, false)                       as has_edd_review,
    coalesce(e.has_rfi, false)                              as has_rfi
from cases c
left join events e using (case_id)
