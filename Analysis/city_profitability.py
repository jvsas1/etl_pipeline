from sqlalchemy import create_engine, text
import pandas as pd

db_path = "Database/data.db"
engine = create_engine(f"sqlite:///{db_path}")

query = text("""
WITH base AS (
  SELECT
    C.city,
    CASE 
      WHEN O.order_status = 'Paid' THEN  (O.unit_price_raw - P.cost_raw) * O.quantity
      ELSE 0
    END AS profit_value,

    CASE
      WHEN O.order_status = 'Shipped' THEN (O.unit_price_raw - P.cost_raw) * O.quantity
      ELSE 0
    END AS potential_value,

    CASE
      WHEN O.order_status IN ('Cancelled','Refunded') THEN (O.unit_price_raw - P.cost_raw) * O.quantity
      ELSE 0
    END AS loss_value
  FROM orders_dd9665 O
  LEFT JOIN products_dd9665 P ON P.sku = O.product_sku
  LEFT JOIN customers_dd9665 AS C  ON C.customer_id = O.customer_id
WHERE C.city IS NOT NULL
)
SELECT
  base.city,
  SUM(profit_value)    AS Profit,
  SUM(potential_value) AS Potential_Profit,
  SUM(loss_value)      AS Loss,
  SUM(profit_value) + SUM(potential_value) - SUM(loss_value) AS Result_With_Potential_Profit,
  SUM(profit_value) - SUM(loss_value) AS Result_Without_Potential_Profit
FROM base

GROUP BY base.city
ORDER BY Result_With_Potential_Profit DESC;
""")

df = pd.read_sql(query, engine)
print(df)
