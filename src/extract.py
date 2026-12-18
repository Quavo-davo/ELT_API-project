import pandas as pd 
import requests
import os 


def get_data(freq,zones=auto, vari):

website= 'https://api.open-meteo.com/v1/forecast?latitude=45.0705&longitude=7.6868&hourly=temperature_2m&start_date=2026-09-18&end_date=2026-12-11'

    params = {
            'latitude' : 45.0705,
            'longitude' : 7.6868,
            'timezone' : zones,
            'start_date' : '2026-09-18',
            'end_date' : '2026-12-10',
            freq : vari
            }
