import os

import requests

def get_bulk_data():
    bulk_url = "https://api.scryfall.com/bulk-data"
    response = requests.get(bulk_url)
    data = response.json()
    oracle_download_url = None
    for dataset in data['data']:
        if dataset['type'] == 'oracle_cards':
            oracle_download_url = dataset['download_uri']
            break
    if oracle_download_url is None:
        raise Exception('No oracle cards found')
    print("Downloading oracle cards from: ", oracle_download_url)
    r = requests.get(oracle_download_url)
    with open("oracle_cards.json", 'wb') as f:
        f.write(r.content)
    print("Oracle cards updated")