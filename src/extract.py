import pandas as pd 
import requests
import os 
import time 

def get_data(freq,vari,zones='auto'):

    website= 'https://archive-api.open-meteo.com/v1/archive' 

    params = {
            'latitude' : 45.0705,
            'longitude' : 7.6868,
            'timezone' : zones,
            'start_date' : '2026-09-18',
            'end_date' : '2026-12-10',
            freq : vari
            }

    reponse = requests.get(website,params=params,timeout=30)
    if not reponse.ok:
        print(reponse.status_code)
        print(reponse.text)
    reponse.raise_for_status()

    result = reponse.json()
    return result

    
