from src.load import load_it, engine_make
from src.extract import get_data
import pandas as pd

def test_load():

    engined = engine_make()

    day = 'daily'
    types ='temperature_2m_max'
    hw = 'auto'
    result = get_data(day,types,hw)

    load_it(result,engined)
    
    df = pd.read_sql_table('weather', engined)
    try: 
       assert not df.empty
       assert "temperature_2m_max" in df.columns
       assert "time" in df.columns

    finally:
        engined.dispose()
