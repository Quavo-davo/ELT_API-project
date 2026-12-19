import pandas as pd
from sqlalchemy import create_engine, URL
from dotenv import load_dotenv
import io
import os
import re
import time
import requests
from src.extract import get_data

def engine_make():
    load_dotenv()
    url_sum = URL.create(
            'postgresql+psycopg2',
            username = os.getenv("USERN"),
            password = os.getenv("PASSI"),
            host = os.getenv("HOSTS"),
            port = int(os.environ["PORTS"]),
            database = os.getenv("DATAS"),
            )
    enginex = create_engine(url_sum)
    return enginex

def load_it(data,enginex):
    jsons = pd.DataFrame(data['daily'])

    try:
        jsons.to_sql('weather', enginex, if_exists='replace', index=False)
        print('done')

    finally:
        enginex.dispose()


