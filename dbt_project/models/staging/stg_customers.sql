select customer_id, customer_name, city, signup_date::date as signup_date
from raw.customers
