select order_date, count(*) filter (where status = 'completed') as completed_orders,
       coalesce(sum(order_revenue) filter (where status = 'completed'), 0)::numeric(16,2) as revenue,
       coalesce(sum(units) filter (where status = 'completed'), 0)::integer as units_sold
from {{ ref('int_order_revenue') }}
group by order_date
order by order_date
