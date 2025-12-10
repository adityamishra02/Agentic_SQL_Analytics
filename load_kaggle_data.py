import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv
load_dotenv()

db_url = os.getenv("DATABASE_URL")
engine = create_engine(db_url)
 
df = pd.read_csv('superstore.csv')
df.columns = [c.lower().replace(' ', '_').replace('-','_') for c in df.columns]

df.to_sql('sales_data', engine, if_exists='replace', index=False)