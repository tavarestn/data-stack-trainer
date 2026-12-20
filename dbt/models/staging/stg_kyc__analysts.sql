select
    analyst_id,
    analyst_name,
    team,
    cast(hired_on as date) as hired_on
from {{ source('kyc', 'raw_analysts') }}
