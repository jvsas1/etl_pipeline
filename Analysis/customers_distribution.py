from sqlalchemy import create_engine
import pandas as pd

db_path ="Database/data.db"
engine = create_engine(f"sqlite:///{db_path}")

from sqlalchemy import text

query = text("""
    SELECT 
       state,
       city,
       COUNT(*) AS Total
    FROM customers_dd9665
    GROUP BY state,city
    ORDER BY Total DESC

""")

df = pd.read_sql(query, engine)
print(df)
