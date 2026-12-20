select date_trunc('month', created_at) as mes, count(*) as casos
from fct_kyc_cases
where created_at >= '2026-01-01' and created_at < '2027-01-01'
group by mes
order by mes
