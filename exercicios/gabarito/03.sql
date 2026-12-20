select case_id, date_diff('minute', created_at, closed_at) / 60.0 as horas
from fct_kyc_cases
where closed_at is not null
