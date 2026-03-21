import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

password = quote_plus('Sanchu@06')
engine = create_engine(
    f'mysql+pymysql://root:{password}@localhost/ecommerce_funnel'
)

# Create database first — run this in MySQL Workbench:
# CREATE DATABASE IF NOT EXISTS ecommerce_funnel;

df = pd.read_csv('../data/ecommerce_funnel_data.csv')
df['Visit_Date'] = pd.to_datetime(df['Visit_Date'])
df.to_sql('sessions', engine, if_exists='replace', index=False)
print(f'Loaded {len(df):,} rows into ecommerce_funnel.sessions')