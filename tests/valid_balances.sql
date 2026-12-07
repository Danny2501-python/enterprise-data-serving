select * from {{ ref('stg_loans') }} where outstanding_vnd < 0 or dpd < 0
