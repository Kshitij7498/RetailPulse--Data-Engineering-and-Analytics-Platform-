select order_item_id, order_id, product_id, quantity,
       unit_price::numeric(12,2) as unit_price,
       discount_pct::numeric(5,2) as discount_pct,
       (quantity * unit_price * (1 - discount_pct / 100.0))::numeric(14,2) as net_line_revenue
from raw.order_items
