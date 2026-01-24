import sys
import pandas as pd 

from sqlalchemy import create_engine
from tqdm.auto import tqdm
import click

pg_user = 'root'
pg_password = 'root'
pg_host = 'localhost'
pg_port = '5432'
pg_database = 'ny_taxi'


dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "lpep_pickup_datetime",
    "lpep_dropoff_datetime"
]

engine = create_engine(f'postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_database}')

# df = pd.read_csv('green_data.csv', dtype=dtype, parse_dates=parse_dates)

# df.head(0).to_sql(
#     name="green_taxi_data_2025_11",
#     con=engine,
#     if_exists="replace"
# )

# df.to_sql(
#     name="green_taxi_data_2025_11",
#     con=engine,
#     if_exists="append"
# )

df_zones = pd.read_csv('taxi_zone_lookup.csv')
df_zones.to_sql(
    name="taxi_zones",
    con=engine,
    if_exists="replace"
)