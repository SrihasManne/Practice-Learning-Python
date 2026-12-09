import pandas as pd
from sqlalchemy import create_engine, URL

url = URL.create(
    drivername="postgresql+psycopg",
    username="evr_sql_app",
    password="5LViU5pLkSjRHECec9NF4wRxxV",
    host="endeavourtech.ddns.net",
    port=50271,
    database="StocksDB"
)

engine = create_engine(url)

df = pd.read_sql_query(
    "SELECT * FROM endeavour.stocks_lookup",
    engine
)

print(df)