import pandas as pd
from sqlalchemy import create_engine

print("Iniciando pipeline...")

engine = create_engine("postgresql://postgres:123456@localhost:5432/iot_db")

df = pd.read_csv("data/temperature_readings.csv")

df.columns = df.columns.str.lower()
df.dropna(inplace=True)

df.to_sql("temperature_readings", engine, if_exists="replace", index=False)

print("✅ Dados enviados!")