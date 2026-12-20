select customer_country,
       count_if(decision = 'OFFBOARD') * 1.0 / nullif(count_if(is_closed), 0) as taxa_offboard
from fct_kyc_cases
group by customer_country
