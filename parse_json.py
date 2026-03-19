import json
from collections import defaultdict

from binder import Binder
from card import Card

def parse_json():
    with open('oracle_cards.json', mode='r', encoding='utf-8') as json_file:
        data = json.load(json_file)
    return data

def build_index(data):
    name_index = {}
    type_index = defaultdict(list)
    for card in data:
        name_index[card["name"].lower()] = card
        type_line = card.get("type_line", "").lower()
        for word in type_line.replace("-", "").split():
            type_index[word].append(card)
    return name_index, type_index

def search_by_name(name, name_index):
    return name_index.get(name.lower())

def search_by_type(card_type, type_index):
    return type_index.get(card_type.lower(), [])