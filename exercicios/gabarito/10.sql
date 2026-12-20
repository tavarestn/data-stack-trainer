select case_id, count(*) as vezes
from raw_kyc_cases
group by case_id
having count(*) > 1
