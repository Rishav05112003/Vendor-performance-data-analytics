import pandas as pd
import os
from sqlalchemy import create_engine, text
import logging
import csv
import time

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name, engine, chunk_size=10000):
    '''Ingest the data into the db in chunks to avoid memory issues'''
    print(f"Uploading {len(df)} rows to '{table_name}' in chunks of {chunk_size}...")
    df.to_sql(
        table_name,
        con=engine,
        if_exists='replace',  # or 'append' if you’re adding
        index=False,
        chunksize=chunk_size,
        method=None
                # inserts multiple rows per statement (faster + memory efficient)
    )
    print(f"✅ Done uploading {table_name}")

def load_raw_data():
    ''' this function loads the CSVs as dataframe and ingest into db'''
    start = time.time()
    for file in os.listdir('data'):
        if '.csv' in file:
            df = pd.read_csv('data/'+file)
            logging.info(f'Ingestig {file} in db')
            ingest_db(df, file[:-4], engine,chunk_size=5000)
            print(df.shape)
    end = time.time()
    total_time = (end - start) / 60
    logging.info('-----------Ingestion complete----------')
    logging.info(f'\nTotal time taken : {total_time} minutes')


if __name__ == '__main__' :
    load_raw_data()
