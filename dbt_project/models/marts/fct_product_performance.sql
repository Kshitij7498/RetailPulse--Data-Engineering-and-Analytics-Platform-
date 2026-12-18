select p.product_id, p.product_name, p.category,
       sum(i.quantity)::integer as units_sold,
       sum(i.net_line_revenue)::numeric(16,2) as net_revenue
from {{ ref('stg_order_items') }} i
join {{ ref('stg_products') }} p using (product_id)
join {{ ref('stg_orders') }} o using (order_id)
where o.status = 'completed'
group by p.product_id, p.product_name, p.category
