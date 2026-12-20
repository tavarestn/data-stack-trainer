select risk_level,
       avg(handling_hours) as media,
       median(handling_hours) as mediana,
       quantile_cont(handling_hours, 0.9) as p90
from fct_kyc_cases
where is_closed
group by risk_level
