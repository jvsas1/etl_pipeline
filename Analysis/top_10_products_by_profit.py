from sqlalchemy import create_engine
import pandas as pd

db_path ="Database/data.db"
engine = create_engine(f"sqlite:///{db_path}")

from sqlalchemy import text

query = text("""
    SELECT 
        Orders.product_sku,
        SUM((Orders.unit_price_raw*Orders.quantity)- (Products.cost_raw*Orders.quantity))  AS Profit      
    FROM orders_dd9665 AS Orders
    LEFT JOIN products_dd9665 AS Products ON Products.sku=Orders.product_sku
    WHERE Orders.order_status='Paid'
    GROUP BY Orders.product_sku
    ORDER BY 
             Profit DESC
    LIMIT 10


""")

df = pd.read_sql(query, engine)
print(df)
