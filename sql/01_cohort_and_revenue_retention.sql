WITH customer_orders_cte AS (
    SELECT
        o.customer_id,
        c.acquisition_channel,
        c.segment,
        DATE_FORMAT(MIN(o.order_date) OVER (PARTITION BY o.customer_id), '%Y-%m-01') AS cohort_month,
        DATE_FORMAT(o.order_date, '%Y-%m-01') AS order_month,
        o.net_revenue,
        o.gross_margin,
        COUNT(o.order_id) OVER (PARTITION BY o.customer_id) AS total_orders
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
)
SELECT
    cohort_month,
    order_month,
    COUNT(DISTINCT customer_id) AS active_customers,
    COUNT(DISTINCT CASE WHEN total_orders > 1 THEN customer_id END) AS repeat_customers,
    ROUND(SUM(net_revenue), 2) AS retained_net_revenue,
    ROUND(SUM(gross_margin), 2) AS retained_gross_margin
FROM customer_orders_cte
GROUP BY
    cohort_month,
    order_month
ORDER BY
    cohort_month,
    order_month;