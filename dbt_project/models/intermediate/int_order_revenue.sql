select o.order_id, o.customer_id, o.order_date, o.status,
       sum(i.net_line_revenue)::numeric(14,2) as order_revenue,
       sum(i.quantity)::integer as units
from {{ ref('stg_orders') }} o
join {{ ref('stg_order_items') }} i using (order_id)
group by o.order_id, o.customer_id, o.order_date, o.status
