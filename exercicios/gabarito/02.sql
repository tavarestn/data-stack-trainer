select count(*) as casos
from fct_kyc_cases
where created_at >= '2026-11-01' and created_at < '2026-12-01'
