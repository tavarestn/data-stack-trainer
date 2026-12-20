select a.team, a.analyst_name, count(*) as fechados
from fct_kyc_cases c
join dim_analysts a using (analyst_id)
where c.is_closed
group by a.team, a.analyst_name
having count(*) > 150
