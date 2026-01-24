import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm
import click

prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'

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
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

@click.command()
@click.option('--pg_host', default='localhost', help='PostgreSQL host')
@click.option('--pg_user', default='root', help='PostgreSQL user')
@click.option('--pg_password', default='root', help='PostgreSQL password')
@click.option('--pg_port', default='5432', help='PostgreSQL port')
@click.option('--pg_database', default='ny_taxi', help='PostgreSQL database name')
@click.option('--pg_table', default='yellow_taxi_data', help='PostgreSQL table name')
@click.option('--data_year', default='2021', help='Year of the data')
@click.option('--data_months', default='01', help='Month of the data')
@click.option('--chunk_size', default=100000, help='Size of data chunks')
def run(pg_host, pg_user, pg_password, pg_port, pg_database, pg_table, data_year, data_months, chunk_size):
    engine = create_engine(f'postgresql://{pg_user}:{pg_password}@{pg_host}:{pg_port}/{pg_database}')

    df_iter = pd.read_csv(
        prefix + f'yellow_tripdata_{data_year}-{data_months}.csv.gz',
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunk_size
    )

    first_chunk = next(df_iter)

    first_chunk.head(0).to_sql(
        name="yellow_taxi_data",
        con=engine,
        if_exists="replace"
    )

    first_chunk.to_sql(
        name=pg_table,
        con=engine,
        if_exists="append"
    )

    for df_chunk in tqdm(df_iter):
        df_chunk.to_sql(
            name=pg_table,
            con=engine,
            if_exists="append"
        )
        print("Inserted chunk:", len(df_chunk))

if __name__ == "__main__":
    run()