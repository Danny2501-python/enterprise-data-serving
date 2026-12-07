create view mart_segment as select segment,count(*) loan_count,sum(outstanding_vnd) outstanding_vnd,
  sum(case when dpd>=30 then outstanding_vnd else 0 end) par30_balance,
  round(100.0*sum(case when dpd>=30 then outstanding_vnd else 0 end)/nullif(sum(outstanding_vnd),0),4) par30_pct
from loans group by segment;
create view mart_portfolio as select count(*) loan_count,count(distinct customer_id) customer_count,
  sum(outstanding_vnd) outstanding_vnd,
  round(100.0*sum(case when dpd>=30 then outstanding_vnd else 0 end)/nullif(sum(outstanding_vnd),0),4) par30_pct,
  round(100.0*sum(case when dpd>=90 then outstanding_vnd else 0 end)/nullif(sum(outstanding_vnd),0),4) par90_pct from loans;
create view mart_dpd as select case when dpd=0 then 'Current' when dpd<30 then '1-29' when dpd<60 then '30-59' when dpd<90 then '60-89' else '90+' end bucket,
 count(*) loan_count,sum(outstanding_vnd) outstanding_vnd from loans group by 1;
create view mart_origination_month as select substr(origination_date,1,7) origination_month,count(*) loan_count,sum(outstanding_vnd) outstanding_vnd from loans group by 1 order by 1;
