SELECT
    o.order_id,
    o.customer_name,
    o.amount AS order_amount,
    COALESCE(s.settled_amount, 0) AS settled_amount,
    (o.amount - COALESCE(s.settled_amount, 0)) AS difference,
    CASE
        WHEN s.order_id IS NULL THEN 'BELUM_MASUK_SETTLEMENT'
        WHEN o.amount != s.settled_amount THEN 'NOMINAL_SELISIH'
        ELSE 'COCOK'
    END AS status_rekonsiliasi
FROM orders o
LEFT JOIN settlements s ON o.order_id = s.order_id

UNION

SELECT
    s.order_id,
    'TIDAK_ADA_DI_ORDER' AS customer_name,
    0 AS order_amount,
    s.settled_amount,
    (0 - s.settled_amount) AS difference,
    'HANYA_DI_SETTLEMENT' AS status_rekonsiliasi
FROM settlements s
LEFT JOIN orders o ON s.order_id = o.order_id
WHERE o.order_id IS NULL;