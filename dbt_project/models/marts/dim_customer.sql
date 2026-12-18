select c.customer_id, c.customer_name, c.city, c.signup_date,
       count(r.order_id) filter (where r.status = 'completed') as completed_orders,
       coalesce(sum(r.order_revenue) filter (where r.status = 'completed'), 0)::numeric(16,2) as lifetime_revenue
from {{ ref('stg_customers') }} c
left join {{ ref('int_order_revenue') }} r using (customer_id)
group by c.customer_id, c.customer_name, c.city, c.signup_date
