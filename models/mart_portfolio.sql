select segment, count(*) as loan_count, count(distinct customer_id) as customer_count,
 sum(outstanding_vnd) as outstanding_vnd,
 sum(case when dpd >= 30 then outstanding_vnd else 0 end) as par30_balance,
 100.0 * sum(case when dpd >= 30 then outstanding_vnd else 0 end) / nullif(sum(outstanding_vnd),0) as par30_pct,
 100.0 * sum(case when dpd >= 90 then outstanding_vnd else 0 end) / nullif(sum(outstanding_vnd),0) as par90_pct
from {{ ref('stg_loans') }} group by segment
