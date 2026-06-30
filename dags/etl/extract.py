import requests
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()

def extract():
        
    API_URL = os.getenv('API_KEYS')

    url = 'https://api.api-ninjas.com/v1/gdp?country=Canada'
    headers = {
        'X-Api-key' : API_URL
    }

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data)

    return df


