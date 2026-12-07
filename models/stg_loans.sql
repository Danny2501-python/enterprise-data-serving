select cast(loan_id as bigint) as loan_id, cast(customer_id as bigint) as customer_id,
segment, cast(origination_date as date) as origination_date,
cast(outstanding_vnd as bigint) as outstanding_vnd, cast(dpd as integer) as dpd
from {{ ref('loans') }}
