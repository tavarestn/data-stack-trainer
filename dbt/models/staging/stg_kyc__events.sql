select
    event_id,
    case_id,
    upper(event_type)                as event_type,
    cast(event_at as timestamp)      as event_at,
    actor                            as analyst_id
from {{ source('kyc', 'raw_kyc_events') }}
