select event_id,
       date_diff('minute', lag(event_at) over (partition by case_id order by event_at, event_id), event_at)
         as minutos_desde_anterior
from stg_kyc__events
