import requests
import openai
from dotenv import load_dotenv
import os
import csv

load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
LIMIT = '100'

url = f'https://api.massive.com/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}'

response = requests.get(url)
data = response.json()

print(data.keys())

tickers = []

example_ticker = {'ticker': 'AMSC', 'name': 'American Superconductor Corp', 'market': 'stocks', 'locale': 'us', 'primary_exchange': 'XNAS', 'type': 'CS', 'active': True, 'currency_name': 'usd', 'cik': '0000880807', 'composite_figi': 'BBG000CP3D44', 'share_class_figi': 'BBG001S70C31', 'last_updated_utc': '2025-12-16T07:06:34.86125599Z'}

for ticker in data['results']:
    tickers.append(ticker)

while 'next_url' in data:
    response = requests.get(f'{data["next_url"]}&limit={LIMIT}&apiKey={POLYGON_API_KEY}')
    data = response.json()

    print(data['status'])

    if data['status'] == 'OK' and 'results' in data:
        for ticker in data['results']:
            tickers.append(ticker)



field_names = example_ticker.keys()

output_csv = 'tickers.csv'

with open(output_csv, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=field_names)
    writer.writeheader()
    writer.writerows(tickers)


