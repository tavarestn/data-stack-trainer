select case_id, event_type, event_at
from stg_kyc__events
qualify row_number() over (partition by case_id order by event_at desc, event_id desc) = 1
