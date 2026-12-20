select c.case_id
from fct_kyc_cases c
left join stg_kyc__events e
  on e.case_id = c.case_id and e.event_type = 'EDD_REVIEW'
where c.risk_level = 'HIGH' and c.is_closed and e.case_id is null
