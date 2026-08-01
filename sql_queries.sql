-- Query 1: Total Revenue per Category

SELECT
    p.category,
    ROUND(
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ),
        2
    ) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;

-- Query 2: Top 10 Customers by Total Order Value

SELECT
    c.customer_id,
    c.customer_name,
    ROUND(
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ),
        2
    ) AS total_order_value
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY
    c.customer_id,
    c.customer_name
ORDER BY total_order_value DESC
LIMIT 10;


-- Query 3: Month-wise Order Count for the Last 12 Months

SELECT
    strftime('%Y-%m', order_date) AS order_month,
    COUNT(order_id) AS total_orders
FROM orders
WHERE date(order_date) >= date('now', '-12 months')
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;

-- Query 4: Customers Who Placed Orders but Never Had Any Item Delivered

SELECT DISTINCT
    c.customer_id,
    c.customer_name
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
WHERE c.customer_id NOT IN (
    SELECT DISTINCT
        o.customer_id
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE oi.delivery_status = 'Delivered'
)
ORDER BY c.customer_id;

-- Query 5: Products with More Returns than Purchases

SELECT
    p.product_id,
    p.product_name,
    SUM(CASE
            WHEN oi.is_returned = 'Yes' THEN 1
            ELSE 0
        END) AS total_returns,
    SUM(CASE
            WHEN oi.is_returned = 'No' THEN 1
            ELSE 0
        END) AS total_purchases
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY
    p.product_id,
    p.product_name
HAVING total_returns > total_purchases
ORDER BY total_returns DESC;

-- Query 6: Return Rate per Category

SELECT
    p.category,
    COUNT(oi.item_id) AS total_items,
    SUM(
        CASE
            WHEN oi.is_returned = 'Yes' THEN 1
            ELSE 0
        END
    ) AS returned_items,
    ROUND(
        (
            SUM(
                CASE
                    WHEN oi.is_returned = 'Yes' THEN 1
                    ELSE 0
                END
            ) * 100.0
        ) / COUNT(oi.item_id),
        2
    ) AS return_rate_percent
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY return_rate_percent DESC;


-- Query 7: Running Totals with Window Function

SELECT
    o.order_date,
    ROUND(
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ),
        2
    ) AS daily_revenue,

    ROUND(
        SUM(
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            )
        ) OVER (
            ORDER BY o.order_date
        ),
        2
    ) AS running_total

FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY o.order_date
ORDER BY o.order_date;


-- Query 8: Ranking with DENSE_RANK

SELECT
    p.product_id,
    p.product_name,

    ROUND(
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ),
        2
    ) AS total_revenue,

    DENSE_RANK() OVER (
        ORDER BY
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            ) DESC
    ) AS revenue_rank

FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id

GROUP BY
    p.product_id,
    p.product_name

ORDER BY revenue_rank;


-- Query 9: LAG() and LEAD() Analysis
-- Purpose: Compare monthly revenue with previous and next month


WITH monthly_revenue AS (
    SELECT
        strftime('%Y-%m', o.order_date) AS order_month,
        ROUND(
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            ),
            2
        ) AS revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY strftime('%Y-%m', o.order_date)
)

SELECT
    order_month,
    revenue,

    LAG(revenue) OVER (
        ORDER BY order_month
    ) AS previous_month_revenue,

    LEAD(revenue) OVER (
        ORDER BY order_month
    ) AS next_month_revenue

FROM monthly_revenue
ORDER BY order_month;


-- Query 10: Multi-Level CTE
-- Purpose: Find customers whose total revenue
-- is greater than the average customer revenue.


WITH customer_revenue AS (
    SELECT
        c.customer_id,
        c.customer_name,
        SUM(
            oi.quantity * oi.unit_price *
            (1 - oi.discount_percent / 100.0)
        ) AS total_revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        c.customer_id,
        c.customer_name
),

average_revenue AS (
    SELECT
        AVG(total_revenue) AS avg_revenue
    FROM customer_revenue
)

SELECT
    cr.customer_id,
    cr.customer_name,
    ROUND(cr.total_revenue, 2) AS total_revenue
FROM customer_revenue cr,
     average_revenue ar
WHERE cr.total_revenue > ar.avg_revenue
ORDER BY cr.total_revenue DESC;


-- Query 11: NTILE for Customer Segmentation
-- Purpose: Divide customers into 4 revenue segments


WITH customer_revenue AS (
    SELECT
        c.customer_id,
        c.customer_name,
        ROUND(
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            ),
            2
        ) AS total_revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        c.customer_id,
        c.customer_name
)
SELECT
    customer_id,
    customer_name,
    total_revenue,

    NTILE(4) OVER (
        ORDER BY total_revenue DESC
    ) AS customer_segment

FROM customer_revenue
ORDER BY total_revenue DESC;


-- Query 12: Year-over-Year Comparison
-- Purpose: Compare yearly revenue with the previous year


WITH yearly_revenue AS (
    SELECT
        strftime('%Y', o.order_date) AS order_year,
        ROUND(
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            ),
            2
        ) AS total_revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY strftime('%Y', o.order_date)
)
SELECT
    order_year,
    total_revenue,

    LAG(total_revenue) OVER (
        ORDER BY order_year
    ) AS previous_year_revenue,

    ROUND(
        (
            (total_revenue - LAG(total_revenue) OVER (ORDER BY order_year))
            * 100.0
        ) /
        LAG(total_revenue) OVER (ORDER BY order_year),
        2
    ) AS yoy_growth_percent

FROM yearly_revenue
ORDER BY order_year;


-- Query 13: FIRST_VALUE() and LAST_VALUE()
-- Purpose: Compare each product's revenue
-- with the highest and lowest revenue product


WITH product_revenue AS (
    SELECT
        p.product_id,
        p.product_name,
        ROUND(
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            ),
            2
        ) AS total_revenue
    FROM products p
    JOIN order_items oi
        ON p.product_id = oi.product_id
    GROUP BY
        p.product_id,
        p.product_name
)
SELECT
    product_id,
    product_name,
    total_revenue,

    FIRST_VALUE(total_revenue) OVER (
        ORDER BY total_revenue DESC
    ) AS highest_revenue,

    LAST_VALUE(total_revenue) OVER (
        ORDER BY total_revenue DESC
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND UNBOUNDED FOLLOWING
    ) AS lowest_revenue

FROM product_revenue
ORDER BY total_revenue DESC;


-- Query 14: Cumulative Distribution
-- Purpose: Find the cumulative distribution
-- of customers based on total revenue


WITH customer_revenue AS (
    SELECT
        c.customer_id,
        c.customer_name,
        ROUND(
            SUM(
                oi.quantity * oi.unit_price *
                (1 - oi.discount_percent / 100.0)
            ),
            2
        ) AS total_revenue
    FROM customers c
    JOIN orders o
        ON c.customer_id = o.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    GROUP BY
        c.customer_id,
        c.customer_name
)
SELECT
    customer_id,
    customer_name,
    total_revenue,

    CUME_DIST() OVER (
        ORDER BY total_revenue DESC
    ) AS cumulative_distribution
FROM customer_revenue
ORDER BY total_revenue DESC;


-- Query 15: Complex CTE - Cohort Analysis
-- Purpose: Group customers by the month of
-- their first purchase


WITH first_order AS (
    SELECT
        customer_id,
        MIN(order_date) AS first_order_date
    FROM orders
    GROUP BY customer_id
),
customer_cohort AS (
    SELECT
        customer_id,
        strftime('%Y-%m', first_order_date) AS cohort_month
    FROM first_order
)
SELECT
    cohort_month,
    COUNT(customer_id) AS total_customers
FROM customer_cohort
GROUP BY cohort_month
ORDER BY cohort_month;


-- Query 16: Self Join with Window Function
-- Purpose: Compare each order with the customer's
-- previous order


WITH customer_orders AS (
    SELECT
        customer_id,
        order_id,
        order_date,

        LAG(order_date) OVER (
            PARTITION BY customer_id
            ORDER BY order_date
        ) AS previous_order_date

    FROM orders
)
SELECT
    c1.customer_id,
    c1.order_id,
    c1.order_date,
    c1.previous_order_date,
    ROUND(
        julianday(c1.order_date) -
        julianday(c1.previous_order_date),
        0
    ) AS days_between_orders
FROM customer_orders c1
ORDER BY
    c1.customer_id,
    c1.order_date;