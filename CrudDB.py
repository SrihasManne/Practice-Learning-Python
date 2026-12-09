import pandas as pd
from sqlalchemy import create_engine, URL

url = URL.create(
    drivername="postgresql+psycopg",
    username="endeavour_test_area",
    password="Endeavour01",
    host="endeavourtech.ddns.net",
    port=50271,
    database="CrudDB"
)

engine = create_engine(url)

df = pd.read_sql_query(
    "SELECT * FROM endeavour_test_area.orders",
    engine
)

print(df)