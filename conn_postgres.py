import pandas as pd
from sqlalchemy import create_engine, URL

url = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password="Srihas@3346",
    host="localhost",
    port=5432,
    database="postgres"
)

engine = create_engine(url)

with engine.connect() as connection:
    print("Successfully connected to PostgreSQL!")